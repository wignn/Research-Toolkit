---
name: docx-precision-editor
description: Edit existing Word DOCX documents surgically while preserving formatting, styles, sections,
  numbering, tables, equations, citations and embedded content. Use for edit Word, revisi naskah, replace
  exact text, redline, tracked changes, comments, and preserving an existing template. Coordinate with
  citation-field-preservation and document-visual-qa. Do not use for deciding campus rules or substantive
  research claims.
---

# DOCX Precision Editor

Respond in Indonesian unless requested otherwise. Treat the input document as immutable. Use a new revision path, not a reconstruction from extracted plain text. Keep the user-approved scope as an edit contract: source path/version, target anchors, authorized operations, protected features, output path, and acceptance checks. Default to review-only if the user asks for an audit; never save an edited file for a review-only request.

## Workflow
1. Identify target by actual chapter/heading, paragraph text, table/cell or comment ID. Record input SHA-256 and inspect document parts, styles, section breaks, tables, footnotes, fields, citations, shapes, revisions, comments and protection status. Resolve duplicate/ambiguous anchors before changing them; do not use guessed page numbers. Render baseline with the same engine that will render final when possible.
2. Choose the least invasive implementation using [references/edit-strategy.md](references/edit-strategy.md). Prefer Word's native editing API for complex fields, tracked changes and comments; use an available local DOCX skill/tool for OOXML edits. Do not assume a Word MCP exists or can preserve all structures. Inspect capabilities and scope first. For a single unambiguous plain body-text change, optionally use `scripts/docx_guard.py replace`; for anything complex, use an appropriate editor instead. Never assign `.text` on a whole paragraph/cell containing mixed runs, fields, links or inline objects.
3. Save as a separate file. Preserve run formatting, paragraph properties, relationships and IDs, section and page setup, header/footer links, numbering, citation objects, equations, drawings, and tracked revisions unless a specific authorized change requires otherwise. Protect citations using citation-field-preservation if installed; do not accept all revisions, update all fields or remove comments unless requested. Do not edit signed, encrypted or restricted files by bypassing protections. Do not use this workflow to falsify records, grades, signatures or approvals.
4. Validate package and semantic changes. Run optional `scripts/docx_guard.py compare` for a structural inventory; interpret changes against the edit contract rather than demanding byte identity after a native Word save. Inspect actual text diff and protected-object semantics. Check no unintended text, section, style, numbering, media or relationship changes. For structural edits, inspect every affected dependency. Read [references/guard-usage.md](references/guard-usage.md) for command examples and limits.
5. Render the output, inspect pages and re-render after corrections (document-visual-qa if available). Use native Word on Windows when exact layout/citation behavior matters; LibreOffice may differ and must not be used to silently resave the original. Never claim visual QA if no renderer/inspection. For redlining, test revisions in the native editor and report if only comments or a textual diff were produced.

## Deliver
Return the revised file, exact edits and affected locations, protected structures checked, structural and visual QA status, and unresolved limitations. Use `PASS`, `FAIL`, `NOT CHECKED` separately for structural, content and visual checks. A structural pass is not a render pass; a Word repair warning is a failure. If no safe edit method exists, deliver an explicit edit plan and leave the original untouched.
