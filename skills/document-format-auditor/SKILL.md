---
name: document-format-auditor
description: Audit document formatting against a supplied institutional guide, template or explicit style
  contract. Use for margin, page size, font, paragraph spacing, indent, heading hierarchy, Roman/Arabic
  page numbers, sections, TOC, table/figure captions, alignment and Word style inconsistencies. Report
  exact locations and evidence; do not invent university requirements or make edits unless asked.
---

# Document Format Auditor

Default to read-only. Separate content quality from formatting compliance. For UNSIKA, use unsika-thesis to establish official requirements; do not equate a sample thesis with a binding rule.

1. Identify source document and rule authority, edition and stage. Create a rule ledger with rule ID, exact locator, value, unit, applicability, and whether mandatory/optional/unknown. Where a guide is missing, audit internal consistency and mark compliance `UNVERIFIED`.
2. Inventory sections, page setup, headers/footers, styles, paragraph/run direct overrides, numbering definitions and level mappings, tables/captions, list of figures/tables, TOC, footnotes and bibliography. Resolve effective properties (defaults, basedOn style chain, paragraph/character style, numbering and direct formatting) where possible. Never treat absent XML property as zero/default without tracing it. See [references/format-checks.md](references/format-checks.md).
3. Compare each applicable location with a verified rule. Separate intentional exceptions (cover, quoted text, captions, landscape tables, bibliography) from defects. Distinguish printed page labels from physical PDF page index and document sections. Report measurements in source and normalized units. Use actual render for wrapping, margins, spacing, widow/orphan and page-number appearance.
4. Return a finding table: ID, severity, location (heading/paragraph/page or section), rule and evidence, observed value, expected value, proposed repair, dependencies. Mark `PASS`, `FAIL`, `UNVERIFIED`, `NOT APPLICABLE`. Avoid a blanket readiness verdict when only a subset was inspected. Do not claim Word displayed a page correctly unless inspected.
5. If asked to repair, change only affected properties through docx-precision-editor. Prefer named styles over mass overrides only when approved; verify each dependent style, numbering and section. Render and re-audit. Preserve live citations; do not use global formatting or reset commands as a shortcut.
