"""Compare both exports with the complete intended text and render PDF previews."""
import argparse
import json
from pathlib import Path
import re
import unicodedata
from zipfile import ZipFile

CONTINUATION = re.compile(r"professional\s+experience\s*[\(\-–—]?\s*continued\s*\)?", re.I)
TRIAL_MARK = re.compile(r"evaluation only[.!]|created with an evaluation copy|aspose\.words.{0,40}copyright|evaluation watermark", re.I)

def normal(text):
    text = unicodedata.normalize("NFKC", text)
    return " ".join(text.replace("\u2022", " ").split())

def check(folder):
    from docx import Document
    from pypdf import PdfReader
    import pypdfium2 as pdfium
    spec = json.loads((folder / "expected.json").read_text(encoding="utf-8"))
    stem = spec["stem"]
    if not re.fullmatch(r"[\w -]+", stem):
        raise ValueError("Invalid filename")
    expected = normal(" ".join(spec["lines"]))
    pdf_path = folder / (stem + ".pdf")
    pages = [p.extract_text() or "" for p in PdfReader(pdf_path).pages]
    word = Document(folder / (stem + ".docx"))
    texts = {"PDF":" ".join(pages), "DOCX":" ".join(p.text for p in word.paragraphs)}
    errors, review = [], []
    with ZipFile(folder / (stem + ".docx")) as package:
        for part in package.namelist():
            if part.startswith("word/") and part.endswith(".xml"):
                xml = package.read(part).decode("utf-8",errors="replace")
                if TRIAL_MARK.search(re.sub(r"<[^>]+>", "",xml)):
                    errors.append("DOCX contains evaluation branding in " + part)
    for kind, text in texts.items():
        if CONTINUATION.search(text):
            errors.append(kind + " repeats the experience heading on a later page")
        if TRIAL_MARK.search(normal(text)):
            errors.append(kind + " contains evaluation branding")
        if not expected or normal(text) != expected:
            errors.append(kind + " text differs from the intended content or reading order")
        if re.search(r"\ufffd|\x00|\[insert\b|\b(?:TODO|TBD|FIXME)\b", text, re.I):
            errors.append(kind + " contains a placeholder or broken glyph")
    if not pages or any(not p.strip() for p in pages):
        errors.append("Empty PDF or blank page")
    density = []
    pdf = pdfium.PdfDocument(str(pdf_path))
    for n, page in enumerate(pdf, 1):
        im = page.render(scale=1.45).to_pil().convert("RGB")
        im.save(folder / ("page-%d.png" % n))
        ink = im.convert("L").point(lambda x: 255 if x < 180 else 0)
        bounds = ink.getbbox()
        if not bounds:
            errors.append("No visible text on page %d" % n)
            continue
        left, top, right, bottom = bounds
        if min(left, top, im.width-right, im.height-bottom) < 20:
            review.append("Check margin or clipping on page %d" % n)
        fill = round((bottom-top)/(im.height - 2*spec["margin"]*1.45), 2)
        rows = [i for i,v in enumerate(ink.getprojection()[1]) if v]
        gap = max((b-a for a,b in zip(rows, rows[1:])), default=0)
        density.append(dict(page=n, vertical_span=fill, longest_internal_gap_pt=round(gap/1.45)))
        if fill < (0.65 if n==len(pdf) else 0.80) or gap > 1.45*60:
            review.append("Check sparse content or large gap on page %d" % n)
    pdf.close()
    report = dict(errors=errors, review=review, layout=density, pages=len(pages),
                  docx_visual_check="separate render required", pdf_visual_check="inspect page PNGs")
    (folder/"quality.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    report = check(parser.parse_args().folder)
    print(json.dumps(report, indent=2))
    raise SystemExit(bool(report["errors"]))
