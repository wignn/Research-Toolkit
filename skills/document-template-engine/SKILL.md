---
name: document-template-engine
description: Create or migrate Word and related academic documents using a supplied official template
  and verified style contract. Use for template skripsi, proposal, institutional letter, document generation,
  structured placeholders, style mapping, front matter, sections, headings, pagination and reusable template-based
  output. Preserve native structures and never invent institutional rules or credentials.
---

# Document Template Engine

Default to a new output file. Work from a verified actual template when given; do not replace it with a generic aesthetic. For campus rules, use unsika-thesis. If no official source is available, label the result provisional and list assumptions.

1. Inventory template identity/version, file format, section map, page setup, styles, numbering, fields, placeholder/content controls, headers/footers, notes, tables, image assets and any macro or protection. Confirm document type, mandatory sections and user data. Do not auto-execute macros or resolve external links. Do not fabricate author data, signatures, dates, approvals or research results.
2. Build a mapping from each semantic role/placeholder to actual target style/section and approved content. Use [references/template-map.md](references/template-map.md). Prefer native Word template instantiation or a copy of existing `.docx`; use installed document authoring tools for actual creation. Do not silently convert `.dotm` or `.docm`, lose macros or remove protection. Reuse named styles, not mass run-level styling.
3. Populate mapped roles and content only. Preserve theme, headers/footers, section numbering, list definitions, tables, cross-reference targets and fields. Place unavailable required data in a separate missing-input report; if placeholder must remain in draft, mark clearly. Do not present incomplete placeholders as final.
4. For migration, map source heading levels and all content (including equations, figures, footnotes, tables, citations) to target; verify reconciliation counts and references. Do not copy only visible text or rebuild without authorized structural transformation. Keep original and show unresolved mappings. Use citation-field-preservation for live citations.
5. Verify style mapping, section/page rules, placeholder completeness, structural integrity and actual rendered pages. Use document-format-auditor and document-visual-qa if available. Deliver document, source template reference, assumptions, mapping exceptions and QA status. A native template does not prove official approval or compliance by itself.
