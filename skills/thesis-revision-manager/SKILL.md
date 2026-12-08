---
name: thesis-revision-manager
description: Track and implement thesis revisions from supervisor/examiner comments, Word annotations,
  meeting notes and revision sheets. Use for revisi dosen, catatan sempro, change requests, version history,
  revision matrices, conflicting instructions, proof of fixes and follow-up decisions. Keep approval and
  completion separate; never fabricate signatures or status.
---

# Thesis Revision Manager

Treat advisor/examiner comments as source records, not instructions to invent approval. Use read-only planning by default; implement changes only when asked. Preserve the actual comment wording and source location; protect sensitive information.

1. Locate source naskah version(s), comments, email/chat excerpts or meeting notes and any existing revision ledger. Distinguish verified direct feedback, student summary and inference. Preserve sources and version hashes where available. Do not treat a filename or unchecked box as approval.
2. Normalize each distinct actionable issue into stable IDs, e.g. `REV-001`. Split compound requests; keep related IDs. Record exact quotation or faithful paraphrase, source/author/date only if known, location, requested outcome, priority, dependencies, scope, planned change and evidence needed. Use [references/revision-ledger.md](references/revision-ledger.md). Mark unresolved or conflicting guidance `NEEDS DECISION`; propose alternatives and an explicit question, not silent scope changes.
3. Order revisions by dependency: research scope and method first, then evidence/results, language, formatting and QA. Route to appropriate skills when installed. For content edits, trace changes to downstream sections/figures/tables/slides. For Word edits, use precision editor and field protection. Prefer one revision file per approved batch with a change log; never overwrite master or remove feedback before confirmation.
4. For each implemented item, capture before/after locations, actual file/version, verification method and result; mark `IMPLEMENTED` only if changed and `VERIFIED` only if evidence confirms the requested fix. If no artifact or approval, use `OPEN` or `UNVERIFIED` appropriately. Approval is a separate explicit advisor state. Reopen when a subsequent change invalidates the fix.
5. Deliver ledger, prioritized next actions, blocked decisions, file versions and concise update for advisor if asked. Do not promise that a revision is accepted just because it was made. Keep previous records for reproducibility.
