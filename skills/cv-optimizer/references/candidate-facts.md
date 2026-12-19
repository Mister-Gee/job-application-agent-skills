# Persistent candidate facts

This is the CV skill's reusable workspace memory, not a shared pool of candidate claims and not global Codex/Claude agent memory. Keep personal data out of the reusable skill package.

## Find the right store before asking

1. Use an explicit candidate/profile path, or the current workspace's `.cv-optimizer/profiles/<candidate-id>/facts.jsonl`. When switching workspaces or hosts, check the source CV's workspace root for this folder too. If a store already exists elsewhere in the user's job-application workspace, use it rather than starting another one.
2. Establish the candidate identity from the current request/CV. Keep different candidates in separate profile directories. A same-name match alone is insufficient; compare supplied contact/source context. Ask only if the identity/store choice is ambiguous.
3. Read current applicable facts before each audit, rewrite or question. Search by employer, project, question meaning, units and time scope. Do not reuse a similarly worded answer with different meaning.
4. When a question is settled, persist its answer immediately, including when no CV is finalized or an application is blocked. Save confirmed claims, qualified estimates, explicit unavailable answers and candidate-denied qualifications so they are not repeatedly requested.

## Record and resolve facts

Use append-only JSONL. Each record has `candidate_id`, `key`, `scope`, `claim`, `value`, `status`, `source_type`, `source_ref`, `recorded_at`, `id` and `supersedes`; optional `revalidate_after` and `notes` explain freshness and measurement basis. `key` describes one precise question/claim, not an entire employer. `status` is confirmed, estimate, unavailable, denied, disputed or unknown. Only confirmed/estimate records support affirmative CV claims; estimates retain their qualifier.

Source types distinguish candidate answers (`user`), actual source documents (`source_document`), public evidence (`public_record`) and derived calculations (`calculation`). Preserve the original evidence pointer and calculation inputs; do not silently mark public evidence or an AI-written draft as candidate confirmation.

An unavailable metric closes that question; use a supported qualitative result. A denied qualification must not become a positive keyword claim. For revalidation with new evidence, preserve the current record ID in supersedes and update revalidate_after. A correction supersedes the applicable prior record for the same candidate, key and scope. Retain history but resolve only current records. If two current records conflict, ask or omit the disputed detail; do not choose the stronger claim automatically.

Settled stable facts do not need re-confirmation on every job. Revalidate time-sensitive facts such as availability, notice period, location, work authorization and salary expectations when their context changes or their specified review date arrives. Overall years of experience is not automatically years in each listed technology.

## Helper

`scripts/candidate_facts.py` uses Python's standard library:

```text
python scripts/candidate_facts.py add --store /workspace/.cv-optimizer/profiles/candidate-id/facts.jsonl --record fact.json
python scripts/candidate_facts.py list --store /workspace/.cv-optimizer/profiles/candidate-id/facts.jsonl --candidate-id candidate-id --query example-project
```

The input JSON supplies the claim's required fields; the helper generates an ID and recording timestamp. Use `supersedes` when correcting an existing fact. An identical settled record is reused rather than duplicated. The helper refuses conflicting unsuperseded values and returns expired/conflicting records as ineligible for automatic reuse. It stores provenance but cannot verify whether a claim is true; the agent must do that work.

Only persist relevant candidate evidence/answers under the user's authorized workflow. Never store credentials, cookies, security answers, bank/identity-document data or unrelated private employer/customer records. Save a redacted abstraction and evidence pointer when necessary. If the store is unwritable, report the exact path/error, keep the current supported work and provide a workspace fallback instead of pretending the answer was saved. Do not modify global agent memory as a substitute.
