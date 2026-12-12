# Skill index

Research Toolkit v4.0.0 contains 44 skills. Use one focused skill for the task; combine only when the output genuinely needs multiple workflows. All skills inherit the integrity requirements in `research-integrity`.

| Area | Skill | Best used for |
|---|---|---|
| Literature | `literature-review` | Bounded search and evidence synthesis |
| Literature | `literature-matrix` | Extracting study comparisons from papers or citation exports |
| Discovery | `research-gap-analyzer` | Evidence-scoped research gaps |
| Discovery | `novelty-checker` | Checking novelty assertions and overlap |
| Design | `methodology-validator` | Question-method-analysis alignment |
| Design | `threats-to-validity` | Validity threats and scope of inference |
| Reproducibility | `reproducibility-auditor` | Data/code/method rerun audit |
| Data | `dataset-auditor` | CSV/data quality and provenance checks |
| Data | `statistical-analysis` | Analysis selection, assumptions, effects, uncertainty |
| Data | `statistical-analysis/scripts/stats_core.py` | Simple paired/independent mean differences and intervals only |
| Data | `scientific-visualization` | Scientific chart design and export verification |
| Data | `scientific-visualization/scripts/plot_csv.py` | Render category summary chart from CSV to SVG/PDF/PNG (Matplotlib optional) |
| Results | `results-discussion` | Evidence-bounded Results and Discussion drafting |
| Integrity | `claim-evidence-auditor` | Claim/source/data traceability |
| Citation | `citation-management` | BibTeX/RIS workflows, metadata, citations |
| Writing | `scientific-writing` | Cross-discipline manuscript drafting/revision |
| Writing | `academic-english-writing` | Academic English composition and structure |
| Writing | `academic-english-editor` | Academic English copyediting |
| Writing | `indonesian-academic-writing` | Indonesian academic language editing |
| Publication | `thesis-to-journal` | Thesis-to-article mapping |
| Publication | `journal-finder` | Sourced venue shortlist |
| Publication | `journal-template-adapter` | Manuscript/template adaptation |
| Publication | `submission-preflight` | Final package checks against venue rules |
| Review | `paper-review` | Scholarly manuscript assessment |
| Review | `peer-review-simulator` | Simulated peer review |
| Review | `reviewer-response` | Point-by-point response tracking |
| Manuscript | `latex-paper-editor` | LaTeX edits with reference preservation |
| Drafting | `paper` | Research paper draft from supplied evidence |
| Drafting | `report` | Technical report draft |
| Proposal | `preflight` | Proposal readiness check |
| Thesis | `unsika-thesis` | UNSIKA-specific checks against supplied rules |
| Thesis | `thesis-consistency-auditor` | Cross-section thesis alignment |
| Thesis | `thesis-defense` | Defense practice |
| Thesis | `thesis-revision-manager` | Revision tracking and implementation |
| Experiments | `performance-benchmarking` | Computer systems experiment design/analysis |
| Word | `docx-precision-editor` | Surgical DOCX editing |
| Word | `citation-field-preservation` | Live citation, TOC, field preservation |
| Documents | `document-format-auditor` | Format checks against supplied rules |
| Documents | `document-diff` | Version comparison |
| Documents | `document-visual-qa` | Rendered document inspection |
| Documents | `document-template-engine` | Document template mapping |
| Tables | `academic-table-designer` | Editable research tables |
| Slides | `academic-slide-designer` | Research presentation design |
| Reference | `research-integrity` | Evidence, citation, provenance, and integrity audit |

### Agent integration status

- **Claude Code:** plugin manifests and local plugin route included; compatibility not end-to-end tested in this environment.
- **Codex, Cursor, Gemini CLI, Antigravity, OpenCode:** supported through the documented Skills CLI route; agent-specific runtime behavior not tested here.
- **Selective local install:** Python installer supports `--skill`, `--list`, `--dry-run`, upgrade backups, and conflict detection.
