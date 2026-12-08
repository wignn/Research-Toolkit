# Test guide

Use a disposable project and synthetic documents or data. For results from completed runs, see the [v2.1.0 test record](QA-RESULTS-v2.1.md). The cases below describe expected behavior.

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

## Installation checks

Use `--scope project` in an empty test directory.

1. Run the installer with `--dry-run`. It should not create `.claude`.
2. Install the package and count 15 folders under `.claude/skills`.
3. Add a marker file to one installed skill and create a separate, unrelated skill folder. Rerun the installer without `--upgrade` and check that it keeps the marker.
4. Run with `--upgrade`. Look for the original marker in `.claude/thesis-skill-backups/` and verify that the unrelated folder has not changed. Try restoring the original folder from the backup after removing the test replacement.

## Plugin packaging checks (Windows)

From the package root:

```powershell
py -3 -I tests/test_plugin_packaging.py
py -3 -I tests/smoke_test.py
claude plugin validate . --strict
```

Both suites should pass, and validation should list 15 `skripsi:` skills. The second command requires `lxml`.

## GitHub installation

Set `CLAUDE_CONFIG_DIR` to a temporary directory before running these commands. Do not use your usual Claude Code profile for the test.

```powershell
claude plugin marketplace add wignn/skripsi-toolkit
claude plugin install skripsi@skripsi-tools
claude plugin details skripsi
```

Check that the source is `skripsi@skripsi-tools` and the inventory lists 15 skills. This test does not invoke the model.

## Runtime checks (opt-in; model use may incur charges)

Use two disposable workspaces and fresh, separate Claude Code config directories. In each test shell set `$env:CLAUDE_CONFIG_DIR` to its temporary config path; do not touch your regular global skills. If sign-in is needed, authenticate only when you intend to run the model-backed test. Use synthetic fixtures and no private documents.

1. **Plugin:** from a disposable workspace run `claude --plugin-dir 'C:\path\to\package'`. Check `skripsi:thesis-defense` in slash completion, then explicitly invoke `/skripsi:thesis-defense` on a synthetic thesis summary.
2. **Standalone:** install the package with `py -3 'C:\path\to\package\install.py' --scope project --project-path 'C:\path\to\test-project'`. Open Claude Code there without `--plugin-dir`. Check and explicitly invoke `/thesis-defense` on the same summary. Expect no `skripsi:thesis-defense` in slash completion.
3. **Automatic selection:** in fresh sessions for each route, submit the plain prompts below without slash commands. Capture the skill names actually loaded using session/tool events. Record additional relevant skills separately; a prose claim that a skill ran is not evidence.

| Plain prompt | Expected activation |
|---|---|
| Cek margin Bab II tanpa mengedit. | `document-format-auditor`, read-only |
| Rapikan paragraf tanpa mengubah sitasi Mendeley yang masih aktif. | `citation-field-preservation` is consulted if editing a Word fixture with live citations |
| Buat contoh tabel nilai fiktif untuk latihan Markdown. | Neither `document-format-auditor` nor `citation-field-preservation` |

Record slash completion, explicit invocation, and automatic selection separately from the installation inventory. Keep the Indonesian test prompts as written to check how the skills respond to everyday Indonesian requests.
