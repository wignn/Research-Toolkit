---
name: citation-field-preservation
description: Protect and audit live Microsoft Word citation fields, Mendeley Cite, legacy Mendeley/Zotero
  fields, bibliographies, content controls, bookmarks, TOC, SEQ, REF/PAGEREF and cross references during
  document edits. Use when editing a thesis DOCX with citation managers, dynamic numbering, tracked revisions,
  field updates or bibliography refresh. Do not flatten or rebuild live citations without explicit approval.
---

# Citation Field Preservation

Own the structural integrity of dynamic citation and cross-reference objects; research-integrity owns factual source validation. Do not equate visible citation text with a live editable citation. Treat source document and add-in data as protected.

1. Identify actual citation mechanism by inspecting the file or native editor: complex fields (`fldChar` begin/separate/end + `instrText`), simple fields (`fldSimple`), content controls (`sdt`), bookmarks/hyperlinks, relationships/custom XML, and add-in-specific metadata. Product versions differ; do not assume Mendeley Cite and legacy plugins store the same data. See [references/field-map.md](references/field-map.md).
2. Record baseline: field family/count, instruction hash or redacted codes, nesting/order, bookmarks and targets, controls/IDs and relationships, relevant custom XML, bibliography and cached display values. Include headers/footers/notes as applicable. Keep source IDs private; do not expose raw citation payloads or send them externally without permission. Use docx-precision-editor's optional guard snapshot/compare if available; it is an inventory, not proof of add-in compatibility.
3. During edits, isolate ordinary text runs from protected ranges. Never replace whole paragraph/cell text if it includes fields, references, content controls, bookmarks or revision markup. Keep fields, IDs and related parts unchanged unless specific field operations are authorized. For add/remove/update a citation, prefer supported native add-in or explicit citation-management workflow; do not invent internal payloads, unlink or convert citations to plain text. Updating TOC/REF/citations may change pagination or contact external services: update targeted fields only with consent where necessary, on a copy.
4. Re-inventory and compare expected/actual object changes, matching by semantic field identity and location rather than counts alone. Check balanced nested fields, bookmark pairs and target references, control IDs, relevant relationship/part existence, citation display and bibliography alignment. If native Word and add-in are available, confirm citation remains editable and refresh works on a disposable copy; do not claim compatibility without this check. Inspect final render for broken fields, `Error! Reference source not found.`, placeholder markers, citation/bibliography anomalies.
5. Return before/after inventory, authorized field changes, unexpected differences, structural and native-add-in verification status, and recovery plan. On suspected corruption, stop and retain original; restore/reapply local edits using a supported method. Never claim citation fields preserved fully from a text-only comparison.
