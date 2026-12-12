# QA results: v4.0.0

Execution date: 2026-12-12. Environment: Windows 11, Python 3.14.6. Offline checks used synthetic fixtures. No external APIs were called during tests.

| Check | Result | Evidence and limits |
|---|---|---|
| Full Python test suite | PASS | `python -m unittest discover -s tests -v`: 18 tests passed. Includes existing DOCX/installer smoke tests and new skill, utility, installer, packaging, and statistics tests. |
| Skill inventory | PASS | 44 `skills/*/SKILL.md` files discovered and included by the installer inventory. |
| SKILL metadata and local links | PASS | Automated tests checked required frontmatter fields/names, skill name syntax, description presence/length, and relative Markdown links. PyYAML 6.0.3 was available in the environment; full YAML parsing was performed for all skill frontmatter. PyYAML is a QA-environment dependency only and is not required at runtime. |
| CSV audit | PASS | Synthetic CSV confirmed row count, missing count, and duplicate IDs. |
| BibTeX and RIS conversion | PASS | Synthetic compact BibTeX and RIS records converted to CSV with DOI/title preserved. Limited supported-field parser, not full standard compliance. |
| DOI syntax | PASS | Offline positive and negative examples executed. |
| DOI providers | NOT RUN | Crossref/OpenAlex/Semantic Scholar requests are explicitly opt-in and were not run during QA. Request construction and record normalization for Crossref/OpenAlex were covered with mocked HTTP responses; live network status and metadata mismatches remain untested. |
| Numeric reconciliation | PASS | Synthetic mismatch detected with nonzero exit. The command tests exact column membership within tolerance only, not semantic correctness. |
| Statistics | PASS | Known paired and independent synthetic arrays matched expected point estimates/intervals. No p-values or assumption diagnostics are provided by the standard-library helper. |
| Installer preview/selective install/upgrade/conflict | PASS | Temp directories verified list, dry run with no changes, selective install, unknown skill rejection, unmanaged conflict skip, explicit replacement, and backup retention. |
| Existing DOCX guard regression | PASS | Existing synthetic smoke cases ran as part of full suite. This does not establish compatibility with Word or live citation managers. |
| Agent runtime integrations | NOT RUN | Claude Code plugin validation and Skills CLI install for all listed agents were not run in this environment. |
| Chart export | PASS | `plot_csv.py` exported synthetic category means with supplied uncertainty as SVG, PDF, and PNG using Matplotlib 3.11.1; tests verified each generated file was non-empty. Visual inspection of the rendered images was not run. |
| Document export | NOT RUN | No DOCX/PDF document render cycle was included. |
| Skill activation/hallucination scenarios | NOT RUN | Automated structural tests do not prove model routing or behavior under pressure. |
| Third-party licensing review | PASS | All four requested repository license files and naskah-id corpus exception were inspected. No third-party source files/scripts or corpus data were copied. |

## Known issues and limits

- Citation parsing supports common BibTeX fields and a subset of RIS tags. Unknown fields, complex macros, and malformed records may be omitted; preserve the original export and validate with a reference manager.
- DOI online lookup uses no user-provided email by default and can fail due to network limits, provider coverage, or non-Crossref/non-OpenAlex identifiers.
- Pairwise statistics helper provides mean differences, approximate 95% t intervals, and Cohen effect-size variants only. It does not validate assumptions, calculate significance, handle complex designs, or replace statistical review.
- The toolkit provides visualization guidance, but no plotting dependency or implemented chart-rendering workflow.
- Cross-agent installation instructions use third-party Skills CLI. Runtime activation and plugin compatibility require separate agent-specific tests.
- Metadata and citation identity verification does not establish that a source supports a manuscript claim.
