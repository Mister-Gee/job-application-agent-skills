# Submission channels

Use the selected channel's current tool schemas and instructions; the names below describe capabilities, not universal callable tool names.

## Email tool

1. Discover the available email connector. If the user says Gmail, use Gmail. Confirm the visible/authenticated sender identity matches the candidate; stop on a mismatch rather than sending from another account.
2. Take the recipient and required subject from the supplied posting or a verified employer application page. Do not infer addresses. Use exactly the employer's requested subject, including spelling/punctuation when specified.
3. Load `write-human` before composing. Write as this candidate to this recruiter for this job. Usually a short introduction, one or two supported examples, a clear attachment sentence and signature suffice. Do not invent company knowledge, enthusiasm, availability, compensation agreement or visa eligibility. Keep confirmation logs and unresolved fact questions out of recruiter-facing prose.
4. Attach the actual latest validated CV using the connector's file-attachment mechanism. A local Markdown link in the email body is not an attachment. Follow the runtime's documented transfer/upload mechanism if it cannot access a local file. Do not claim that a filename alone proves upload or change to another channel silently.
5. Use a clean filename when helpful. If copying a reviewed file, verify identical bytes. Confirm that only intended documents are attached; exclude audit notes, application profiles and drafts of unrelated candidates.
6. If the user requested an email preview, show the complete recipient, subject, body and attachments, then wait for approval. CV review alone does not imply an email-preview requirement. An explicit instruction to send the application authorizes a normal covering email unless it requires a new consequential decision. Obey any stricter active tool rule.
7. Check the ledger for a prior completed or uncertain attempt before sending. Send once within the applicable authority. Use a draft-send tool only when its own prerequisites are met; do not invent review of an unseen saved draft.
8. Inspect the result, then read the stored sent message if available. Verify sender, recipient, subject, body, `SENT` status and attachment name/type/size. If possible and needed, compare the stored attachment bytes with the prepared hash; do not claim byte verification when only metadata was read. Return the tool-provided sent-message link.

A returned `SENT` label is evidence of sending, not recipient delivery/read confirmation. Record a later bounce separately. If the send times out, use the candidate account's Sent state and exact intended recipient/subject/materials to reconcile before any repeat attempt.

## In-app browser / application form

1. Read the active browser/computer-use instructions. Use the in-app surface when requested and available. The surface's API names, tab lifecycle, upload controls, screenshots, approval rules and handoff/completion requirements come from that runtime, not this skill.
2. Navigate from the employer's published application link. Verify employer, job/requisition and visible candidate account before entering data. Reuse a suitable signed-in session through supported UI. A Google browser identity does not grant unrelated Gmail access.
3. Fill from confirmed candidate facts and compatible reusable answers. Read all qualifiers: years overall versus framework years, current country versus work authorization, expected versus previous salary. Do not accept browser defaults as candidate answers.
4. Prepare only requested materials. If a form requires a new answer, fee, legal declaration, assessment, account creation or unexpected data-sharing permission, determine whether the user has authorized it and follow the active tool's rules. Ask a focused question or request its documented handoff when needed. Do not guess, solve an assessment as the candidate, or bypass login/bot-protection steps.
5. Upload the exact CV/letter and inspect the displayed filename and parser results where available. Correct parsed employer/title/date/contact fields from the actual CV. Upload success is not submission success. If upload is unsupported, preserve prepared work and state the exact missing capability.
6. Re-read required answers, job identity, attachment filenames and review status before the final action. Proceed if already authorized and allowed by the runtime; do not ask again just because the next button is Submit. If approval is required, ask only after all authorized preparation is concrete and reviewable.
7. Read the resulting confirmation or application-status page. Save its text, URL and reference number when available. A redirect, click, toast or disabled button with no explicit successful submission evidence is ambiguous.
8. Close/mark the browser activity as its runtime requires, including its special manual-takeover behavior. Do not fake a completion message after handing control to the user.

## Failures and retries

Retry reversible retrieval/navigation/upload failures only when a specific transient cause makes a retry useful; keep attempts bounded. Do not retry a final send/submit until it is clear the first did not complete. If the outcome cannot be established, use `SUBMISSION_UNVERIFIED`, record what was attempted and ask for the precise next action rather than claiming success or generating another application.

Stop at closed postings, genuinely unmet hard eligibility criteria and unauthorized obligations. Continue other suitable jobs in a batch. Use an alternative channel only if it is published for the same employer/job and is within the user's authorization; do not turn an upload failure into an unsolicited email to a guessed contact.
