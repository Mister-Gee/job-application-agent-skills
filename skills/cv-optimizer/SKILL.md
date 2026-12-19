---
name: cv-optimizer
description: Optimize a complete CV using persistent candidate facts, targeted evidence research, job alignment, specific accomplishments and a source-backed professional template. Use for CV audits, rewrites or revisions; does not discover jobs or submit applications.
---

# CV Optimizer

Produce a job-specific CV that a recruiter can scan and a parser can read, using only the candidate's actual experience. Apply the four user-provided prompts in [references/prompts.md](references/prompts.md) as the diagnostic foundation. Read that reference when beginning an optimization or when the user requests one of its individual modes.

## Inputs and scope

Default to the entire CV: summary, skills, every role, projects, education and final document. Use a narrow edit only when requested. Read [references/candidate-facts.md](references/candidate-facts.md) first to resolve the candidate's fact store and reuse settled answers. Before asking for missing facts, follow [references/evidence-research.md](references/evidence-research.md) to recover relevant evidence from available permitted sources. For document generation, use [references/templates-and-quality.md](references/templates-and-quality.md).

Use the source CV, target job description, and candidate-confirmed supporting facts. Ask for a missing CV or job description when required for the requested work. Accept one job description; five are needed only for the original cross-job phrase-frequency exercise. With a CV alone, perform the metrics and generic-language audits without claiming job alignment.

Respect an audit-only request. Otherwise carry the audit into a tailored draft using available facts, and complete the fact-resolution workflow below before delivering the final optimized CV. Continue independent work while waiting. Label drafts provisional when they contain unresolved blockers. Keep the source CV intact and save any requested artifact as a separate tailored version.

## Resolve missing facts before finalizing

After the diagnostic passes, identify factual gaps: uncertain metrics, vague achievements, candidate ownership, missing relevant experience, conflicting dates or titles, and unsupported qualifications. Distinguish blocking gaps from optional enrichment. A blocker affects an included claim, essential qualification or required user decision. Extra metrics or detail for already-supported work are enrichment; they need not stop a complete, useful qualitative CV. Record the affected role/bullet, source, status and disposition outside the CV. Persist settled candidate answers immediately in the per-candidate fact store.

After checking scope and sources, ask the user directly about unresolved blockers. Group related questions by role in manageable batches, prioritizing facts that materially affect job fit or the strength and accuracy of the CV. Quote or identify the affected bullet so the user knows what to answer. Do not re-ask facts already supplied clearly in the CV or conversation.

For metrics, ask for the actual value, unit, period, scope, and measurement or estimate basis as needed. For a percentage improvement, establish comparable before-and-after values or the basis of the reported percentage. Clarify whether the outcome belongs to the candidate or the team. Candidate confirmation is sufficient for ordinary CV facts; request supporting records when a discrepancy or calculation needs them, without demanding confidential employer data.

Ask focused follow-ups for ambiguous or contradictory evidence required by the proposed wording. Resolve each such claim in one of the following ways.

- Confirmed with a usable source or an explicit candidate answer.
- Confirmed as an estimate with a defensible basis and wording that preserves uncertainty.
- Omitted or expressed qualitatively within the available evidence. Keep unanswered questions distinct from explicitly unavailable or declined information.
- Confirmed as experience or a qualification the candidate does not have, and therefore excluded from claims of fit.

A non-response or elapsed time does not resolve a question. If a blocking answer is pending, ask and wait for it, or remove the optional unsupported claim and record its omission; do not retain an unsupported claim in a final CV. Optional enrichment can remain deferred while the supported CV is complete. If the user explicitly asks to proceed without further answers, finish using only supported facts and disclose material omissions outside the CV. Do not pressure the user for an unavailable metric or re-ask a settled answer already saved for the same candidate, scope and time period. Revalidate only when a relevant conflict, expiry or changed situation gives a specific reason.

Before finalizing, reconcile answers against source evidence and the current fact store. No blocker may remain in the included claims. Each resolution must lead to supported wording, an omission or a clearly stated qualification gap; unresolved optional enrichment is not an automatic failure. Explain evidence limitations outside the CV.

## Truth before optimization

- Never invent numbers, employers, dates, titles, credentials, tools, responsibilities, outcomes, or eligibility. A requirement in a job advert is not evidence of candidate experience.
- Preserve the candidate's actual ownership: contribution is not leadership, team impact is not automatically individual impact, and a project is not employment.
- Use candidate-confirmed estimates only when their basis is clear; preserve qualifiers such as "about." Do not calculate improvements without supplied comparable values, units, and time periods.
- Separate "absent from this CV" from "candidate lacks this qualification." Ask before concluding the latter. Do not hide genuine gaps with keywords.
- Keep unconfirmed metrics and questions outside the submission-ready CV. A concrete qualitative result is acceptable when no defensible number is available.
- Do not claim a universal ATS score, guaranteed screening success, or reliable AI-detector avoidance. If reporting keyword coverage, label it as a comparison against the supplied description, not an employer's ATS result.

## Four diagnostic passes

### 1. Metrics

Inspect every role and identify where a recoverable metric would materially improve the evidence. Consult settled facts and relevant artifacts before asking. Record useful questions against the original bullet, deduplicate them and ask a small high-value group by role. Candidate scope, difficult constraints, actual features and supported qualitative outcomes can be stronger than a forced number. Do not request metrics mechanically for every bullet, invent hypothetical achievements or make optional enrichment a finalization blocker.

### 2. Key phrases

Extract up to 20 meaningful phrases, ranked by explicit requirements, role importance, and repetition. Prioritize technical skills, tools, methodologies, and role-specific language over generic filler. For the original five-description mode, show how many descriptions contain each phrase and exclude generic phrases such as "strong communication skills" unless they occur in all five. For other input counts, explain the adaptation; do not fabricate frequency or pad a thin advert to reach 20.

Keep the applied-to job's requirements separate from aggregate themes across other jobs. Cross-reference phrases against the CV with the source evidence, current wording, and status: supported, needs clarification, or absent. Preserve exact terminology where it truthfully describes the same skill. Do not imply that adjacent technologies are interchangeable.

### 3. Alignment

Identify three things directly: language mismatches for the same evidenced skill, requirements absent from the CV, and content using space without supporting this role. Explain why each matters and propose a specific edit or question. Prioritize essential qualifications and the most relevant achievements. Compress less relevant material without changing chronology or deleting facts that the user requires retained.

### 4. Generic language

Inspect every bullet for interchangeable phrasing, including "responsible for," "worked with cross-functional teams," "assisted in," and results without context. For each weak bullet, identify the missing detail: what was built or changed, the candidate's action, tools, audience, scale, constraints, collaborators, or outcome. Supply a rewrite only when the facts support it; otherwise ask exactly what information would make it specific. Preserve truthful supporting roles rather than replacing "assisted" with an exaggerated ownership verb.

## Tailor and apply write-human

Load `write-human` before drafting or rewriting the CV. Resolve it from the active skill catalog, or use the portable pack's sibling `../write-human/SKILL.md`. Read its vocabulary and post-write checklist references and apply the prose pass after job alignment. If unavailable, disclose the limitation and use the specificity and plain-language rules below without claiming that the skill was loaded.

The writer is the candidate; the reader is a recruiter or hiring manager for the supplied role; the purpose is to demonstrate fit through verified work. Use the candidate's existing voice where useful. Prefer concrete actions and outcomes over inflated adjectives, corporate filler, repetitive stock verbs, and unsupported self-praise.

Adapt write-human to a CV: retain conventional section headings and concise experience bullets; do not force essay sentence-length quotas, personal opinions, humor, or first-person storytelling. Remove filler vocabulary without removing accurate technical terms, official titles, certifications, or relevant employer terminology. For example, keep "robust regression" when it names an evidenced method. Natural writing must not change facts or reduce useful keyword precision.

Rewrite and reorder supported material to foreground the target role. A bullet can state action, context or tool, and evidenced result when those facts exist; do not impose identical structures on all bullets. Include a summary only when it adds specific, supported information. Add keywords in relevant experience or skills sections, never as hidden text, repetition, or an unsupported keyword block.

## Preserve substance and recover missing depth

Tailoring means selecting and explaining relevant evidence, not automatically shortening the CV. The user prefers substantive CVs over scant summaries. Do not default to a one-page limit, a fixed bullet cap, or a word-count target. Honor explicit employer or user limits; otherwise use the length supported by the candidate's relevant experience. Two pages are appropriate when useful evidence needs the space; do not pad a thin evidence base merely to fill them.

Before rewriting, inventory the source's roles, distinct accomplishments, relevant responsibilities, technical depth, projects, education, and credentials. Compare the draft against that inventory. Each meaningful item should be retained, merged without losing its useful detail, or omitted for a specific relevance or duplication reason. Keep this as a working check rather than a mandatory lengthy report. Do not reduce a multi-year role or contract to a generic one-line summary when the source contains distinct relevant evidence.

For recent or highly relevant roles, explain the work sufficiently for a hiring manager to assess it: systems or features delivered, individual responsibilities, technical decisions or difficult constraints, integrations, operational scope, and outcomes where supported. Use distinct bullets for distinct contributions; merge duplicates. Less relevant roles can be shorter. A skills list does not replace experience evidence, and adding keywords to it does not compensate for removing substantive accomplishments.

If the source gives a relevant role or project only one vague bullet, search for evidence first and ask targeted questions if still useful: what features or workflows the candidate personally built, how the system worked, which technologies they actually used, what problem or constraint they solved, and what changed as a result. Apply the fact-resolution workflow to these answers. Do not manufacture architectural decisions, feature lists, or results from a job title or tech stack.

Describe relevant selected projects with their purpose, the candidate's contribution, useful implementation detail, and supported result instead of only a name and technology list. Include links only when supplied or verified. Keep a supported qualitative accomplishment even when a metric is unavailable; missing numbers alone are not a reason to delete experience.

Check for over-compression before delivery. Short role descriptions must reflect the available relevant evidence, not an arbitrary template. If a substantial background still produces a sparse draft, review what was removed and whether additional facts need to be recovered. Fix missing content before adjusting layout. Do not repeat skills or use inflated prose to simulate depth.

## ATS-readable output

Start from the source-backed structure and bundled style in [references/templates-and-quality.md](references/templates-and-quality.md), adapting it to the candidate's career stage and employer requirements. A familiar template does not excuse generic content. Use the bundled renderer when appropriate, or reproduce the same structure with available document tools; run extraction/content checks and inspect all pages. Do not describe an adaptation as an officially endorsed CV or promise an interview/offer.

Follow the employer's requested file type. For generated documents, prefer a simple single-column layout, conventional headings such as Experience, Education, and Skills, readable text, and consistent dates. Keep contact details in the main body. Avoid layout tables, text boxes, icons as labels, and image-only text for essential information. Do not claim every ATS rejects decorative layouts; use simplicity to reduce parsing risk.

Use readable body text, usually 10.5-12 pt, with enough spacing to distinguish roles and sections. Inspect the rendered page for both crowding and excessive unused space. Do not shrink text or spacing to force one page, or enlarge fonts and gaps merely to disguise missing content. Let the content determine page count and use balanced spacing with sensible page breaks.

For DOCX or PDF deliverables, use the corresponding available document skill. Inspect extracted text for missing content, reading order, headings, dates, and contact details, and inspect rendered pages for layout when tools permit. Report unavailable visual or extraction checks accurately. Do not label Markdown-only output as a validated DOCX or PDF.

## Delivery and checks

Return the complete supported CV when included claims and required decisions are resolved; do not withhold it just because optional enrichment remains. Include a short explanation of consequential edits and material qualification gaps or evidence limitations. For an audit-only request, return the audit and its questions without implying unresolved facts are confirmed. Keep diagnostics separate from the CV. Provide the phrase cross-reference and bullet-level findings when requested or useful; avoid burying the CV under a long report.

Before delivery:

- Trace every substantive added or changed claim to the source CV or candidate confirmation. Check numbers, dates, ownership, and credentials against those sources.
- Verify that all blockers in included claims have a recorded resolution or supported omission. List optional enrichment separately. A provisional draft with unresolved included claims is not the final deliverable.
- Confirm that new settled facts, estimates, unavailable answers and corrections are saved to the right candidate's fact store and that superseded records are not reused.
- Check that keyword edits describe supported experience and that the human-writing pass preserved technical accuracy.
- Compare the final CV with the source inventory for lost relevant accomplishments or technical detail. Confirm that the CV presents the candidate's depth rather than only a compressed overview, and inspect page density and readability for document deliverables.
- Confirm that the four requested diagnostic passes were performed or state which could not be completed because inputs were missing.
- Check the final document for duplicated bullets, generic filler, unfilled placeholders, and notes accidentally included in application content.
- Report actual validation performed and material limitations. Do not submit, email, or upload the CV unless separately authorized.
