# Test results: v3.0.0

The checks below ran on Windows with Claude Code 2.1.339, Python 3.14.6, and Skills CLI 1.10.1. Installation tests used disposable directories and did not change active profiles.

| Check | Result | Evidence |
| --- | --- | --- |
| Plugin packaging | Passed | `py -3 -I tests/test_plugin_packaging.py`: 3 of 3 tests passed. The marketplace entry and plugin share the `research` ID, and the installer and plugin share 18 skill folders. |
| Standalone installer and helpers | Passed | `py -3 -I tests/smoke_test.py`: 9 of 9 tests passed. The installer placed `paper`, `report`, and `preflight` in a temporary project, preserved unrelated same-name skills during upgrade, and backed them up when replacement was explicitly requested. |
| Claude Code validation | Passed | `claude plugin validate . --strict --json` listed 18 `research:` skills and no `skripsi:` entries. |
| Fresh plugin installation | Passed | A temporary profile installed `research@skripsi-tools` from the local catalog. `claude plugin details research` listed version 3.0.0 and all 18 skills. |
| Plugin migration | Passed locally | A temporary profile installed `skripsi@skripsi-tools` from a local snapshot of v2.2.0. After updating the local catalog, the profile installed `research@skripsi-tools` and removed the old plugin. The new inventory listed all 18 skills. |
| Codex and Antigravity installation | Passed locally | Skills CLI copied all 18 skill folders and their supporting files into separate temporary projects. Installed files matched the checkout. |
| Paper and report drafting behavior | Not tested | No model-backed tests ran. See the [acceptance scenarios](SMOKE-TESTS.md#paper-and-report-acceptance-scenarios). |
| GitHub installation and migration | Not tested for v3.0.0 | The verification above used local sources, not a GitHub-hosted v3.0.0 catalog. |
