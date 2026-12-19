"""Render UTF-8 JSON with name, contact, optional headline and ordered sections.
Each section has title and items. Each item is a plain paragraph string or an
object with heading, optional detail and bullets (list of strings). A section
may set new_page to true. Outputs are written to a new directory only."""
import argparse
import json
from pathlib import Path
import re
from xml.sax.saxutils import escape
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import reportlab
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, SimpleDocTemplate, PageBreak
from check_cv import check, CONTINUATION

T = json.loads((Path(__file__).resolve().parents[1]/"assets/professional-template.json").read_text())
M = T["margin_points"]
B = T["body_size"]
L = T["leading"]

fonts = Path(reportlab.__file__).parent/"fonts"
for directory, regular, bold in [
        ("C:/Windows/Fonts", "times.ttf", "timesbd.ttf"),
        ("/Library/Fonts/Microsoft", "Times New Roman.ttf", "Times New Roman Bold.ttf"),
        ("/usr/share/fonts/truetype/liberation2", "LiberationSerif-Regular.ttf", "LiberationSerif-Bold.ttf"),
        ("/usr/share/fonts/truetype/dejavu", "DejaVuSerif.ttf", "DejaVuSerif-Bold.ttf"),
        (fonts, "Vera.ttf", "VeraBd.ttf")]:
    if all((Path(directory)/file).is_file() for file in (regular,bold)):
        for key,file in [("body_font_pdf",regular),("bold_font_pdf",bold)]:
            pdfmetrics.registerFont(TTFont(key,str(Path(directory)/file)))
            T[key]=key
        break
else:
    raise ValueError("No supported Unicode font pair available. Configure a local TTF pair.")

def blocks(data):
    yield "name", data["name"], False
    if data.get("headline"):
        yield "headline", data["headline"], False
    yield "contact", data["contact"], False
    if not data["sections"]:
        raise ValueError("No sections")
    for i, section in enumerate(data["sections"]):
        if not isinstance(section["items"], list) or not section["items"]:
            raise ValueError("Expected non-empty section items")
        page_break = bool(i and section.get("new_page"))
        heading = section["title"].strip().upper()
        if not CONTINUATION.fullmatch(heading):
            yield "section", heading, page_break
            page_break = False
        elif not any(s["title"].strip().upper() == "PROFESSIONAL EXPERIENCE"
                     for s in data["sections"][:i]):
            yield "section", "PROFESSIONAL EXPERIENCE", page_break
            page_break = False
        for index, item in enumerate(section["items"]):
            start_page = page_break and index == 0
            if isinstance(item, str):
                yield "body", item, start_page
                continue
            if not isinstance(item.get("bullets"), list) or not item["bullets"]:
                raise ValueError("Use a paragraph for non-bulleted entries")
            yield "entry", item["heading"], start_page or bool(item.get("new_page"))
            if item.get("detail"):
                yield "detail", item["detail"], False
            for value in item["bullets"]:
                yield "bullet", value, False

def render(data, folder, stem):
    if not re.fullmatch(r"[\w -]+", stem):
        raise ValueError("Use a filename stem with letters, digits, spaces, underscores or hyphens")
    rows = list(blocks(data))
    if any(not isinstance(s,str) or not s.strip() for k,s,_ in rows):
        raise ValueError("All content must be non-empty text")
    folder.mkdir(parents=True, exist_ok=False)
    doc = Document()
    page = doc.sections[0]
    page.page_width, page.page_height = map(Pt,A4)
    page.left_margin = page.right_margin = page.top_margin = page.bottom_margin = Pt(M)
    doc.core_properties.author = data["name"]
    doc.core_properties.title = data.get("headline", "CV")
    doc.styles["Normal"].font.name = T["body_font_docx"]
    flow = []
    for kind, text, br in rows:
        title = kind in {"section","name","entry"}
        center = kind in {"name","headline","contact"}
        keep = kind in {"name","section","entry","detail","headline"}
        bullet = kind=="bullet"
        size = {"name":T["name_size"], "section":T["section_size"], "entry":B+0.5,
                "headline":B+1,"detail":B-0.5,"contact":B-0.5}.get(kind,B)
        leading = max(size+3,L)
        before = {"section":9, "entry":5}.get(kind,0)
        after = {"entry":1, "section":4, "name":3, "headline":2}.get(kind,4)
        if br:
            flow.append(PageBreak())
        st = ParagraphStyle(kind, fontName=T["bold_font_pdf"] if title else T["body_font_pdf"],
                            fontSize=size, leading=leading, alignment=int(center), spaceBefore=before,
                            spaceAfter=after, keepWithNext=keep, leftIndent=14 if bullet else 0,
                            bulletIndent=2, bulletFontName=T["body_font_pdf"], bulletFontSize=B,
                            splitLongWords=True, allowWidows=False, allowOrphans=False)
        flow.append(Paragraph(escape(text),st,bulletText="\u2022" if bullet else None))
        style = {"name":"Title","section":"Heading 1","entry":"Heading 2","bullet":"List Bullet"}.get(kind,"Normal")
        p = doc.add_paragraph(style=style)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.LEFT
        fmt = p.paragraph_format
        fmt.space_before, fmt.space_after = Pt(before), Pt(after)
        fmt.line_spacing, fmt.keep_with_next, fmt.keep_together = Pt(leading), keep, True
        fmt.page_break_before = br
        if bullet:
            fmt.left_indent, fmt.first_line_indent = Pt(15), Pt(-12)
        run = p.add_run(text)
        run.font.name, run.font.size, run.bold = T["body_font_docx"], Pt(size), title
        run.font.color.rgb = RGBColor(0,0,0)
    for line in doc.styles["Title"].element.findall(".//"+qn("w:pBdr")):
        line.getparent().remove(line)
    doc.save(folder/(stem+".docx"))
    pdf = SimpleDocTemplate(str(folder/(stem+".pdf")), pagesize=A4, leftMargin=M-6,
                            rightMargin=M-6, topMargin=M-6, bottomMargin=M-6,
                            title=doc.core_properties.title, author=data["name"])
    pdf.build(flow)
    spec = dict(stem=stem, margin=M, lines=[s for _,s,_ in rows])
    (folder/"expected.json").write_text(json.dumps(spec,indent=2),encoding="utf-8")
    return check(folder)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input",type=Path)
    parser.add_argument("--out",type=Path,required=True,help="New private output folder")
    parser.add_argument("--stem",default="CV")
    args = parser.parse_args()
    result = render(json.loads(args.input.read_text(encoding="utf-8-sig")),args.out,args.stem)
    print(json.dumps(result,indent=2))
    raise SystemExit(bool(result["errors"]))
