---
name: literature-matrix
description: Use when extracting comparable study details into a literature matrix or prior-work table from supplied papers, BibTeX, RIS, or citation-manager exports.
---

# Literature Matrix

Input: source files or accessible papers and the research question. Output: a traceable CSV/Markdown matrix plus missing-field and comparability notes.

1. Inventory source files; preserve original files. For BibTeX conversion, run `python tools/research_toolkit.py literature-matrix references.bib > literature-matrix.csv` from the toolkit checkout. It exports common fields only and is not full BibTeX validation.
2. Read primary sources where accessible. Record one row per study and a stable key/DOI; capture question, theory/construct, context, design, sample/data, measures, analysis, findings, limitations, and relevance.
3. Mark absent or inaccessible information `NR` (not reported) or `not verified`, never infer it from a title or abstract.
4. Compare studies only when constructs, units, populations, or outcomes are sufficiently aligned. Explain incompatible measures.
5. Deliver source-to-row traceability, search boundary, access limitations, and conflicts. Keep author-reported facts distinct from reviewer interpretation.

Do not invent references, metadata, results, or research gaps. Verify DOI and bibliographic details against primary/publisher records when access permits.