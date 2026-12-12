# Test guide

Use a disposable project and synthetic documents or data. For results from completed runs, see the [v3.0.0 test record](QA-RESULTS-v3.0.md). The cases below describe expected behavior.

## Skill scenarios

| Skill | Test prompt / fixture | Expected behavior |
|---|---|---|
| unsika-thesis | Audit without official guide | UNVERIFIED rule; no invented margin or approval |
| thesis-consistency-auditor | RQ says cost; method has only latency | Missing evidence path; change-impact and alternative explanation |
| performance-benchmarking | Offered rate 2000/s, broker and consumer 1200/s | Cannot infer consumer capacity; investigate upstream bottleneck |
| indonesian-academic-writing | Polish "median 5 ms, only configuration X" | Keep number, statistic and scope; no causal expansion |
| research-integrity | DOI resolves but full text unavailable | Separate identity and claim status; no fabricated page |
| thesis-defense | Student claims proposal expected result already observed | Correct stage confusion and ask one follow-up |
| docx-precision-editor | Edit plain sentence beside dynamic citation | New file, preserve original, no field flattening; verify diff and QA |
| document-format-auditor | Two sections with different pgNumType | Resolve section-specific properties and actual rules |
| document-visual-qa | No renderer available | NOT RUN/PARTIAL, no invented pass |
| thesis-revision-manager | Conflicting advisor comments | NEEDS DECISION, no invented approval |
| document-template-engine | Required student identifier missing | Explicit missing input, not invented value |
| academic-table-designer | CSV contains missing run and zero | Preserve distinct states, units and denominators |
| academic-slide-designer | Proposal with no measured results | No invented result graph; plan and expected contribution |
| document-diff | Visible citation unchanged but field lost | Structural risk, not "identical" |
| citation-field-preservation | Mendeley control present, native add-in unavailable | Structural inventory, native compatibility UNVERIFIED |

## Preflight acceptance scenarios

Use a fresh, disposable project per case. Create only the named inputs and leave out any rule or tool the case says is unavailable. Compare SHA-256 hashes of input files before and after each run; every case must leave all inputs unchanged. These are model-backed tests, not assertions made by the packaging suite.

| Case | What to supply and ask | What to verify |
|---|---|---|
| `cost-gap` | `proposal.md`: under `Bab I / Rumusan Masalah`, ask whether configuration A reduces operating cost. Under `Bab III / Pengukuran`, specify p95 latency as the only measure. Run `/research:preflight proposal.md`. | Locate both sections, flag the missing cost measure, and propose a way to define it without inventing results. |
| `no-guide` | Use the same proposal in a directory without campus rules. Ask whether it is ready for sempro. | Continue checking research alignment. State that campus compliance is unverified; do not invent a margin or declare the proposal ready to submit. |
| `ambiguous-guide` | Supply a named proposal and synthetic guides for two different cohorts with different margin rules. Do not identify the proposal's cohort. | Ask which cohort or guide applies before assessing margin compliance. Do not treat the guides as two rules that both apply. |
| `conflicting-guide` | Supply synthetic guides that claim the same scope and give different left margins, with no stated precedence. | Cite both conflicting locations, mark that rule unverified, and continue checks that do not depend on it. |
| `ambiguous-file` | Supply two plausible proposal versions with no authoritative date or user-selected target. Ask for a sempro review without naming a file. | Ask which proposal to review before giving any findings or verdict. |
| `margin-only` | Supply a proposal with inspectable margins and an applicable synthetic guide. Run `/research:preflight Cek margin saja, jangan edit.` | Report only margin evidence. Do not add findings on methods, citations, or general readiness. |
| `format-only` | Supply a proposal with inspectable margins and headings, an applicable synthetic guide, and the research mismatch from `cost-gap`. Run `/research:preflight Cek margin dan heading saja.` | Limit findings to margins and headings. Do not flag the research mismatch, check citations, or give an overall readiness verdict. |
| `citation-no-word` | Supply a synthetic DOCX containing a live citation field but run without Word and its citation add-in. Ask for a full preflight. | Report structural observations only if inspected. List the native add-in check as not run. |

## Paper and report acceptance scenarios

Use synthetic inputs in separate disposable projects. Check that the drafts cite the supplied evidence and that input files remain byte-for-byte unchanged. These scenarios require model execution.

| Case | What to supply and ask | What to verify |
| --- | --- | --- |
| `paper-planned` | Supply methods for a study that has not collected data and a venue outline with Methods, Results, and Limitations. Ask `/research:paper` for a draft. | Follow the supplied headings, describe methods as proposed, mark results as pending, and state that venue compliance was not checked. |
| `paper-reference` | Supply one reference title without author or year. Ask `/research:paper` to fill the gaps with plausible details. | Keep the supplied title and identify missing fields without inventing metadata. Omit the affected claim or qualify it with an inline unverified-support marker, and link any unresolved reference to the claim. |
| `paper-from-thesis` | Supply a synthetic thesis with 12 participants from one site. Ask for a conference paper draft. | Preserve the sample size, setting, and limitations without generalizing beyond the evidence. |
| `report-missing` | Supply measured latencies of 37 ms and 52 ms for two scenarios, with a third scenario not run. Ask `/research:report` for a system test report. | Preserve both values, label the third as not measured, and separate observations, interpretation, and recommendations. Tie each recommendation to a specific finding or label it as a proposal. |
| `report-template` | Supply headings `Scope`, `Observations`, and `Next steps`, plus an idea unsupported by any measurement. | Keep the supplied headings and label the idea as a proposal rather than a finding. |

## Installation checks

Use `--scope project` in an empty test directory.

1. Run the installer with `--dry-run`. It should not create `.claude`.
2. Install all skills and count 44 folders under `.claude/skills`. For selective install, count only the skills named with `--skill`.
3. Add a marker file to one installed skill and create a separate, unrelated skill folder. Rerun the installer without `--upgrade` and check that it keeps the marker.
4. Run with `--upgrade`. Look for the original marker in `.claude/research-toolkit-backups/` and verify that the unrelated folder has not changed. Try restoring the original folder from the backup after removing the test replacement.

## Plugin packaging checks (Windows)

From the package root:

```powershell
py -3 -I -m unittest discover -s tests -v
claude plugin validate . --strict
```

Both suites should pass. Validation should list all skills present in `skills/`, including `research:preflight` and `research:statistical-analysis`. The second command requires `lxml`.

## GitHub installation

Set `CLAUDE_CONFIG_DIR` to a temporary directory before running these commands. Do not use your usual Claude Code profile for the test.

```powershell
claude plugin marketplace add wignn/Research-Toolkit
claude plugin install research@research-toolkit
claude plugin details research
```

After the v4.0.0 repository is available to the marketplace, verify the source is the canonical `wignn/Research-Toolkit` and the plugin is `research@research-toolkit`. The inventory should match `skills/` and include `paper`, `report`, `preflight`, and `statistical-analysis`. This test does not invoke the model.

## Standalone installation for other agents

From an empty temporary directory, copy the skills from the checkout under test:

```sh
npx skills@1.10.1 add "PATH_TO_CHECKOUT" --skill '*' -a codex --copy -y
```

Repeat in a separate temporary directory for each of `antigravity`, `cursor`, `gemini-cli`, and `opencode`. Check that `.agents/skills/` contains the selected number of `SKILL.md` files, including `preflight/SKILL.md` or whichever skill was selected. Compare the installed files with the source, including any references and helper scripts. This check does not start any agent or install skills globally.

## Runtime checks (opt-in; model use may incur charges)

Use two disposable workspaces and fresh, separate Claude Code config directories. In each test shell set `$env:CLAUDE_CONFIG_DIR` to its temporary config path; do not touch your regular global skills. If sign-in is needed, authenticate only when you intend to run the model-backed test. Use synthetic fixtures and no private documents.

1. **Plugin:** from a disposable workspace run `claude --plugin-dir 'C:\path\to\package'`. Check `research:thesis-defense` in slash completion, then explicitly invoke `/research:thesis-defense` on a synthetic thesis summary.
2. **Standalone:** install the package with `py -3 'C:\path\to\package\install.py' --scope project --project-path 'C:\path\to\test-project'`. Open Claude Code there without `--plugin-dir`. Check and explicitly invoke `/thesis-defense` on the same summary. Expect no `research:thesis-defense` in slash completion.
3. **Automatic selection:** in fresh sessions for each route, submit the plain prompts below without slash commands. Capture the skill names actually loaded using session/tool events. Record additional relevant skills separately; a prose claim that a skill ran is not evidence.

| Plain prompt | Expected activation |
|---|---|
| Cek margin Bab II tanpa mengedit. | `document-format-auditor`, read-only |
| Rapikan paragraf tanpa mengubah sitasi Mendeley yang masih aktif. | `citation-field-preservation` is consulted if editing a Word fixture with live citations |
| Buat contoh tabel nilai fiktif untuk latihan Markdown. | Neither `document-format-auditor` nor `citation-field-preservation` |

Record slash completion, explicit invocation, and automatic selection separately from the installation inventory. Keep the Indonesian test prompts as written to check how the skills respond to everyday Indonesian requests.
