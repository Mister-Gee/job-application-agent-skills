# Job application skill pack

The pack contains three cooperating skills:

- `job-search-and-apply`: new workflow for a supplied advert, a shortlist or a bounded job search, including authorized email/browser submission and receipts.
- `cv-optimizer`: whole-CV tailoring, per-candidate memory, targeted evidence research, a professional template and PDF/DOCX checks.
- `write-human`: the existing prose skill and its reference files, unchanged.

`apply-to-matching-jobs` is not used or included. No personal CV, candidate facts, mailbox data, credentials or past application receipts are included.

## Invocation

Codex:

```text
Use $job-search-and-apply to find backend roles matching my CV in [locations/work models]. Prepare a shortlist and let me review each tailored CV before applying. Use Gmail for email applications and the in-app browser for forms.
```

Claude Code:

```text
/job-search-and-apply Find backend roles matching my CV in [locations/work models]. Prepare a shortlist and let me review each tailored CV before applying. Use the connected email and browser tools.
```

For a known advert, supply it directly; no search profile is necessary. After reviewing an application, a message such as "Send this application through Gmail" authorizes the normal covering email and selected CV for that job. A new consequential choice still needs an answer. For batch applications, state the filters, channels, count and review policy. A skill does not schedule recurring runs by itself.

## Local installation

The shared `SKILL.md` format works with Codex and Claude Code, but local tools and logins must be connected separately. Copy each required skill folder from `skills/` to the host's skill directory. Preserve or back up an existing folder before updating it; do not create duplicate same-name copies in multiple Codex discovery locations.

- Current Codex documentation lists personal skills under `~/.agents/skills/` and repository skills under `.agents/skills/`. This machine also exposes existing skills from `~/.codex/skills/`; preserve that established location rather than duplicating existing `cv-optimizer` or `write-human` folders.
- Claude Code personal skills use `~/.claude/skills/`; repository skills use `.claude/skills/`. `agents/openai.yaml` is Codex UI metadata, not a Claude tool configuration.
- A local install is not proof of compatibility with Claude.ai, Cowork, cloud/scheduled sessions, every ATS, or an unavailable browser surface. Check the target host's actual skill/tool support. Individual skill ZIPs are provided for hosts that support skill imports, subject to that host's installation rules.

Official references checked for this pack:

- [OpenAI skill authoring and local discovery](https://learn.chatgpt.com/docs/build-skills)
- [Claude Code skills and installation scopes](https://code.claude.com/docs/en/skills)

## Capabilities required at runtime

Search/web retrieval is needed for discovery. An email connector that can send messages with actual file attachments is needed for email applications. Browser form applications need a supported browser surface and upload controls. PDF/DOCX generation and validation need suitable document tools. Reuse the available signed-in session through its documented controls; this pack does not install connectors or copy authentication between hosts.

If a capability is unavailable, the workflow reports the exact limitation and retains prepared materials. It must not substitute an unrequested channel silently or report submission from a click alone.

## Artifact helper

The new skill includes a Python-standard-library helper to fingerprint the actual application files. It neither approves nor submits anything:

```text
python skills/job-search-and-apply/scripts/artifact_manifest.py create --job-id employer-requisition --out materials-v1.json path/to/cv.pdf
python skills/job-search-and-apply/scripts/artifact_manifest.py verify materials-v1.json
```

Use a new manifest filename for a new material version; the helper refuses to overwrite existing records. A successful check establishes byte identity, not factual truth, PDF readability or user approval. Those remain separate checks.

## Private data and CV generation

Run both hosts in the same candidate workspace or point them to the same per-candidate store. Answers live under .cv-optimizer/profiles/<candidate-id>/facts.jsonl in that workspace. Keep this folder private and outside version control. The skill reads stable answers before asking, preserves corrections and distinguishes unknowns from declined answers. It searches for corroborating material within the authorized scope. It cannot establish individual ownership just because an employer used a technology.

See [candidate facts](skills/cv-optimizer/references/candidate-facts.md), [template and export instructions](skills/cv-optimizer/references/templates-and-quality.md) and [public board lookup](skills/job-search-and-apply/references/discovery.md). The PDF and DOCX helper uses Python 3.10+ and the packages in skills/cv-optimizer/requirements.txt. Other helpers use the standard library. Existing CVs, uploaded postings and evidence stay out of the distributed pack.

Use a specific invocation when the older application skill is also installed. No job search is scheduled automatically. Search results and rendered documents still require judgment and review. An ATS match or an offer cannot be guaranteed.
