# Editing decision table
| Task | Preferred path | Protect / verify |
|---|---|---|
| Plain text in one ordinary run | Minimal run-local edit | Confirm exactly one anchor, same rPr/pPr |
| Text across differently formatted runs | Native Range or targeted run edits | Map formatting spans; don't collapse runs |
| Citation, TOC, REF, PAGE, SEQ, bibliography | Native field-aware editor or citation add-in | Inspect field codes and cached results; no global update |
| Tracked change/comment | Native tracked-change/comment APIs or verified OOXML implementation | Authors/dates genuine, revision range valid, no blanket acceptance |
| Paragraph style change | Change intended pStyle/direct override only | Effective style inheritance and nearby numbering |
| Page numbering/margins | Modify correct sectPr and headers/footers | First/even/default relationships, start and format, page breaks |
| Table cell edit | Preserve grid/span/merge and cell paragraph | Row repeat, height/width, border and caption |
| Equations, embedded OLE, drawing/textbox | Native supported operation or refuse unsafe mutation | Preserve OMML, IDs, relationships and media |
| Template migration | document-template-engine | Full mapping, all pages and live fields |

A DOCX is an OPC ZIP. Inspect `[Content_Types].xml`, `word/document.xml`, `word/styles.xml`, `word/numbering.xml`, `word/settings.xml`, relationships, headers/footers, notes and custom XML when relevant. Preserve namespace declarations (including compatibility prefixes) and unknown extensions. Never make regex substitutions across raw XML or rebuild a manuscript from Markdown for a local revision. Use XML libraries preserving namespaces; confirm new part relationships and content types. If the application performs broad normalization, explain semantic equivalence rather than hiding the changes.

For a Word document open in a live session, confirm the exact document path and unsaved state; do not manipulate the same file on disk concurrently. Use Save As or copy first, not a live modification without a backup. If the source has tracked changes, do not accept/reject unless specifically authorized. Do not auto-refresh all fields or links; updating an external link may send data or trigger unexpected changes. Preserve original revision history separately.
