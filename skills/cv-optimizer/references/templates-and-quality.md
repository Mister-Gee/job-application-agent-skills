# Source-backed template and quality gate

## Template basis

Default to a simple single-column professional adaptation of the [Harvard Mignone Center bullet-point resume template](https://careerservices.fas.harvard.edu/resources/bullet-point-resume-template/) and its [published template PDF](https://cdn-careerservices.fas.harvard.edu/wp-content/uploads/sites/161/2024/07/resume-bullets.pdf). Use its familiar identity/sections/reverse-chronological experience/bullet structure; adapt education placement and length to an experienced candidate. This is a locally implemented adaptation, not a copied Harvard-branded document, a Harvard endorsement of the candidate or a proven offer-generating format.

[MIT career guidance](https://capd.mit.edu/resources/resumes/) supports familiar consistent formatting and specific descriptions of what the candidate did and how. Its student-focused page-count advice is not a blanket limit for this user's substantive professional CVs. Useful white space aids scanning; excessive empty space is a layout/substance problem, not a reason to invent more text.

[Greenhouse's parsing guidance](https://support.greenhouse.io/hc/en-us/articles/200989175-Unsuccessful-resume-parse) identifies complex layouts, columns and contact details in headers/text boxes as parsing risks. [Lever's parsing guidance](https://help.lever.co/s/article/Understanding-Resume-Parsing) supports readable Word/PDF documents and distinguishes them from image resumes. These sources support simple structure, not a claim that every ATS behaves identically or that a parser test predicts ranking.

Sources checked during pack creation, 19 December 2026. Recheck current employer/platform rules when they matter, especially file type/size limits.

## Bundled structure

`assets/professional-template.json` defines the implemented template's typography, margins and source URLs. `scripts/render_cv.py` produces matching PDF/DOCX from structured approved content, plus expected-text and quality records. It requires `reportlab`, `python-docx` and `pypdf`; rendering inspection may use `pypdfium2` or other available document tools. Read its `--help` and use its JSON input contract. If unavailable, use a suitable installed document tool with the same structure; disclose unperformed checks.

Put name/contact in the main body, then a job-relevant summary when it adds evidence, professional experience, relevant skills/projects and education. Select another section order when the candidate's evidence or employer requirements justify it. Keep historical titles and dates accurate. Prefer readable 10.5-12 point body text, normal margins, simple bullets and restrained emphasis. Do not use photos, ratings, sidebars or decorative icons as substitutes for content.

## Content must earn the space

Build an inventory before rewriting: every role, distinct contribution, technical decision, integration, constraint, result, project and credential. Record retained, merged and omitted items with reasons. Highly relevant roles need concrete evidence of systems/features, personal actions, actual tools, constraints or outcomes where supported. A technology list alone does not prove work. Avoid repeated achievements across employment and projects, recycled summaries and generic responsibility bullets.

If the content looks thin, first recover evidence or clarify important work. Do not hide missing substance through font size, giant gaps, empty headings, duplicated skills or padded prose. A short early contract may need only a concise specific bullet; a multi-year core role should not lose distinct useful evidence just to match a template.

## Verify before delivery

Use one Professional Experience heading. When experience spans pages, start the next page directly with the next role or remaining content. Never add a continuation label. For a deliberate break before a role, set new_page on the role item.

Use a watermark-free renderer for previews and exports. Inspect the actual PDF and DOCX for trial branding, including document headers and graphics. Do not display or deliver evaluation-stamped previews. If a converter adds branding, regenerate from the source with a clean renderer. If Word rendering is unavailable, disclose that limitation and provide the verified PDF preview.

1. Trace substantive claims to source records; reconcile new answers with memory and preserve approximate metrics. No unresolved included claim, fabricated keyword or placeholder may survive.
2. Compare against the source inventory for missing roles, outcomes, technical detail and scope. Check chronology and contacts. Avoid silently compressing a substantial background into a scant page.
3. Export in the requested type. Extract the final PDF/DOCX text and compare all intended content. For the bundled renderer, inspect its quality report and use `scripts/check_cv.py` to repeat checks after edits.
4. Render every PDF page and inspect it. Check clipping, overlap, orphan headings, broken glyphs, crowded lines, large blank areas and uneven page density. Review any automatically flagged sparse page; a flag is a heuristic, not proof of bad design. Fix content or pagination before changing font/margin density. Do not force an arbitrary page count or fill white space with unsupported material.
5. If providing DOCX, inspect the DOCX's own rendered output when possible; a matching PDF from the same data is not proof Word will paginate identically. State any DOCX-rendering limitation.
6. Deliver the complete accessible CV and concise material changes. Keep long audits, questions and source URLs outside the application document unless requested. No ATS score or offer guarantee.

## Render and check

Use Python 3.10+ with reportlab, python-docx, pypdf, pypdfium2 and Pillow. Run the [renderer](../scripts/render_cv.py) from the skill directory with a private folder that does not already exist. Rerun the [checker](../scripts/check_cv.py) after edits against the same expected content. Use a fresh directory for intentional content revisions.

    python scripts/render_cv.py approved.json --out application-v1 --stem Candidate_CV
    python scripts/check_cv.py application-v1

Input shape, using fictional data to illustrate the syntax only

    {"name":"Example Candidate","contact":"City, email@example.test","headline":"Backend Engineer",
     "sections":[{"title":"Experience","items":[{"heading":"Engineer, Example Ltd","detail":"2020 - 2024","bullets":["Built the order returns API in C#."]}]},
     {"title":"Skills","items":["C#, PostgreSQL"]}]}

Order sections in the input. Only set new_page on a section when the document structure warrants it. For extra context add a plain string paragraph to items. Delivery files are the named PDF and DOCX. All JSON and page images are for internal review only. Check quality.json for errors and review flags. Density flags measure vertical span and internal gaps and do not assess writing quality. Check every page and any non-Latin names with the actual installed fonts. If DOCX layout needs verification use a local Word-compatible renderer. A missing dependency calls for a suitable fallback or disclosure of unfinished checks.
