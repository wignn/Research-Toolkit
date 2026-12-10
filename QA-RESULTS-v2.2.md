# Test results: v2.2.0

Environment: Windows, Claude Code 2.1.339, Python 3.14.6, and lxml 6.1.1.

| Check | Result | Evidence |
| --- | --- | --- |
| Plugin packaging | Passed | `py -3 -I tests/test_plugin_packaging.py`: 3 of 3 tests passed. Version 2.2.0 and all 16 skills match the expected package. |
| Standalone installer and helper scripts | Passed | `py -3 -I tests/smoke_test.py`: 8 of 8 tests passed. A temporary project installation included `preflight/SKILL.md`. |
| Catalog validation | Passed | `claude plugin validate . --strict --json`: exit code 0; listed 16 skills, including `skripsi:preflight`. |
| Local plugin discovery | Passed | `claude --plugin-dir <package> plugin details skripsi` under a temporary configuration listed `skripsi@inline` v2.2.0 and all 16 skills. |
| Preflight invocation, read-only behavior, and automatic selection | Not tested | No model-backed run was performed. See the [preflight acceptance scenarios](SMOKE-TESTS.md#preflight-acceptance-scenarios). |
| Standalone installation for other agents | Passed | Skills CLI 1.10.1 copied all 16 skills from the local checkout into disposable projects for `antigravity`, `codex`, `cursor`, `gemini-cli`, and `opencode`. The installed skill files and supporting resources matched the source. |
| Invocation on other agents | Not tested | The copy check verifies installer targets and files, not skill discovery or model behavior inside each host. |
| GitHub installation of v2.2.0 | Not tested | The v2.2.0 changes have not been published. |

See the [v2.1.0 test record](QA-RESULTS-v2.1.md) for the previous release's GitHub installation check.
