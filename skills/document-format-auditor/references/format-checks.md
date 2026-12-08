# Format audit checklist
- Paper: section-specific size/orientation, page width/height, top/bottom/left/right/gutter, mirrored margins, header/footer distances. 1440 twips = 1 inch; 567 twips approximately 1 cm; half-points for w:sz; line spacing units depend on lineRule (auto versus exact/atLeast). Distinguish raw values from effective layout.
- Typography: actual font family incl. theme resolution, size, bold/italic, language and script-specific fonts, heading hierarchy and style inheritance, direct exceptions. Check font availability in render environment.
- Paragraph: first line/hanging, left/right, line and before/after spacing, contextual spacing, keepNext/keepLines, widowControl, pageBreakBefore, tab stops. Do not infer manual blank paragraphs are required.
- Pagination: sectPr for each section, type (nextPage/continuous/odd/even), pgNumType (fmt/start), headers/footers (first/even/default), link-to-previous, titlePg and even/odd settings. Check visible numbering and no unexplained blank pages. Page breaks alone cannot change numbering format.
- Numbering: abstractNum, numId, ilvl, restart/overrides, heading association, caption SEQ/REF, cross references and bibliography style. Validate TOC field and headings; do not update all fields blindly.
- Tables: grid widths, merge/span, row height, repeat header, page breaks and caption; check landscape section and return to portrait.
- Diagrams/figures: resolution, aspect ratio, caption location, anchor/wrapping, cross-reference and readability. Do not treat visual location as text order.

Example (illustrative, not UNSIKA rule): `F-03 | MAJOR | Section 2, pp. 5-9 | guide p. 12, left margin 4 cm | observed 3 cm | fix sectPr only | recheck page breaks and tables`. If guide p.12 is unavailable, write UNVERIFIED instead of asserting a 4 cm rule.
