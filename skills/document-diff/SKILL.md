---
name: document-diff
description: Compare versions of Word documents, PDFs, slides and text to identify substantive, structural,
  formatting and visual changes. Use for before-after revisions, revision verification, changed paragraphs,
  numbers, tables, citations, sections, tracked changes and version drift. Distinguish actual observed
  differences from expected changes; report limitations rather than relying on byte or page counts alone.
---

# Document Diff

Default to read-only. Identify baseline and candidate by actual paths/content, stage and intended revision scope; compute hashes where possible. Never assume the latest timestamp is authoritative. Preserve both files and choose comparison layers appropriate to the user request.

1. Establish comparison contract: exact versions, authorized changes, expected invariants, scope (content, formatting, structure, rendered visual), and whether revisions/comments should be included. Use [references/comparison-protocol.md](references/comparison-protocol.md).
2. Extract and align by stable heading, paragraph text anchor, table/row/column identifier or slide title, not raw page number alone. Preserve hierarchy, equations, tables, footnotes, captions, tracked changes and field semantics in extraction as far as tools support. Use native Word Compare on copies when available; do not overwrite originals or automatically accept resulting revisions. Report extraction blind spots and ambiguities.
3. Identify insertions, deletions, substitutions and moves with exact before/after snippets/locators. Separate wording-only changes from changed numeric values/units, claim certainty, citations, formulas, scope, methodology or conclusions. Distinguish formatting-only changes and expected repagination.
4. For DOCX, inspect OPC part inventory, protected fields, styles, numbering, sections, media, comments/revisions and relationship changes. If docx-precision-editor is installed, optionally run its `scripts/docx_guard.py compare` (read-only) from its actual location. Hash changes are signals, not proof of lost semantics; equal counts are not proof of identity. For PDF/slides compare render and content; align by content anchor when pages shift. Use visual QA for release checks.
5. Classify changes `EXPECTED`, `UNEXPECTED`, `UNVERIFIED`, or `NEEDS REVIEW`; give severity and consequences. Return version IDs, summary, evidence table, invariant checks, unresolved differences, and readiness for the requested scope. Never declare exact identity solely on extracted text or visual appearance. If only text extraction is available, report structural/visual comparison not performed.
