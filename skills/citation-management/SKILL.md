---
name: citation-management
description: Use when importing, converting, deduplicating, validating, or formatting citations in BibTeX, RIS, Zotero, Mendeley, or manuscript reference lists.
---

# Citation Management

Input: citation files or manager export, target style or venue instructions, and preservation constraints. Output: validated records, conversion notes, and unresolved metadata.

1. Preserve originals and identify format, encoding, citation keys, fields, and live Word fields. Use `python tools/research_toolkit.py literature-matrix refs.bib` for a limited common-field CSV export.
2. Verify DOI syntax offline with `python tools/research_toolkit.py doi-check 10.1234/example --offline`, or request metadata verification online only when network access is allowed. The online command queries Crossref, OpenAlex, and Semantic Scholar independently; provider failures are reported without treating missing records as invalid DOIs.
3. Confirm metadata against Crossref/OpenAlex or a publisher primary record; report provider, access status, and field-level differences. Semantic Scholar is optional and may be unavailable. Do not treat metadata existence as claim support.
4. Deduplicate only with explainable keys and report candidates; do not merge ambiguous records automatically. Preserve Zotero/Mendeley citation fields in DOCX.
5. Apply the requested style only from supplied/current venue instructions. Return malformed and unresolved records separately.

Never invent authors, dates, titles, pages, DOI, or citation keys. Metadata validators provide evidence, not a guarantee of correctness.