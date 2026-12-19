# Working records

Keep all candidate/job data in the user workspace, outside reusable skill directories. Use an existing profile or application ledger when available; adapt its schema without destructively rewriting history. For a single application a small manifest and receipt suffice. Do not require empty configuration files before starting.

Suggested repeat-use layout:

```text
job-applications/
  answers.jsonl
  preferences.json
  applications.jsonl
  jobs/<job-id>/posting.md
  jobs/<job-id>/cv.pdf
  jobs/<job-id>/claims.md
  jobs/<job-id>/materials.json
  jobs/<job-id>/receipt.json
```

## Candidate facts and questions

Use the same per-candidate store as cv-optimizer. Read its sibling references/candidate-facts.md and use the current workspace's .cv-optimizer/profiles/<candidate-id>/facts.jsonl unless a specific existing store is supplied. Keep a separate application history per candidate. Reuse the same workspace or an explicit absolute store across both hosts. Do not maintain a second copy of the CV answers.

Record a stable ID, claim, employer/project scope, provenance, observed/confirmed date, status and any `supersedes` ID. Allowed statuses include confirmed, candidate estimate, disputed and unknown. A candidate-confirmed estimate must retain its qualifier and basis. Append corrections; do not retain a contradicted old version as current.

Examples of distinct claims: years of overall professional experience; years using a specific framework; a particular API's before/after response times; tests written across layers; a measured code-coverage percentage. Do not substitute one for another. A calculation record must retain inputs, units, workload and formula. A drop from 8 seconds to 2 seconds supports 75% less time for the measured operation only.

For each factual question, distinguish:

- **Blocking:** an unsupported/conflicting claim to be included, required application answer, or fact materially determining eligibility/fit. Resolve it, omit the optional claim, or mark the application awaiting an answer.
- **Enrichment:** a useful extra detail for otherwise supported work. Ask when it materially strengthens the CV; it need not stop a supported qualitative draft or unrelated job.

Read the active `cv-optimizer` completion rules. Do not declare an unsupported claim resolved because the candidate did not answer. Avoid promoting a generated draft to independent evidence or persisting its inferred claims as confirmed facts.

## Reusable application answers

Before reuse, check complete question meaning, units/timeframe, employer/role/jurisdiction scope, source, freshness and the current conversation. Store stable confirmed facts for reuse. Treat motivation answers, salary expectations, availability, notice period, work authorization and sponsorship as scoped and/or time-sensitive; record a revalidation date when useful. A stored answer is not permission to send another application.

Retain non-sensitive candidate answers supplied for reuse in workspace records as part of this workflow, including when the application remains blocked. Do not write to global agent memory. Do not store credentials, tokens, security answers or identity-document contents. Avoid retaining sensitive screening answers beyond the current application without explicit permission; store the encountered-field metadata instead. Never infer demographic, disability, criminal-history or consent answers.

## Materials and authorization

Save a job ID, canonical source, intended recipient/site, CV/letter paths and content hashes, validation results, and the applicable user instruction. Separate review of content from authority to transmit it. Track whether the user requested CV review, email preview, or authorized a bounded batch. Do not convert one-job authorization into a standing sending policy.

Save the actual reviewed bytes in a separate versioned directory before presenting them. Never overwrite a reviewed copy with a revision. The artifact helper records hashes. Approval comes from the user. Record actual review/send instructions and their conversation references separately. A changed hash means changed bytes; check whether a material content change requires review. Clean-filename copies may reuse content approval only if their bytes match and the target/job scope is unchanged.

## Application events and receipts

Record employer, role, job ID, source URL, channel, status, event timestamp, material hashes, last completed step, receipt IDs/links and blocker/retry decision. Write state changes as append-only events, not just one overwritten status.

Before a final attempt, append `SUBMITTING` with its target and material identity. If interrupted or timed out after the action, reconcile Gmail Sent, the ATS status or a confirmation record using available authorized tools. Do not reset to `PREPARED` and resend merely because there was no success response.

For email, save returned message/thread ID, `SENT` label, recipient, subject and observed attachment names/sizes. For a browser form, save the visible confirmation/application status, URL and reference number if present. Never record session cookies, access tokens or raw credential state. Later bounce or rejection notices are new states, not proof that the original send never occurred.

Keep per-job question/answer IDs and any unresolved facts sufficient to resume. In a batch, one site's blocker normally affects that job, not every other prepared job.
