# Test results: v2.1.0

Environment: Windows build 26200, Claude Code 2.1.339, Python 3.14.6, and lxml 6.1.1. Installation checks used a temporary Claude Code profile.

| Check | Result | Evidence |
| --- | --- | --- |
| Plugin packaging | Passed | `py -3 -I tests/test_plugin_packaging.py`: 3 of 3 tests passed. The catalog points to the root plugin, and its 15 skills match the standalone installer. |
| Installer and helper scripts | Passed | `py -3 -I tests/smoke_test.py`: 8 of 8 tests passed with synthetic documents and CSV data. |
| Catalog validation | Passed | `claude plugin validate . --strict`: exit code 0; the catalog lists 15 skills. |
| Local plugin discovery | Passed | `claude --plugin-dir <package-folder> plugin details skripsi`: 15 skills from `skripsi@inline`. |
| Local marketplace installation | Passed | Claude Code installed v2.1.0 and listed 15 skills without additional hooks or MCP servers. |
| GitHub installation | Passed | Claude Code fetched `wignn/skripsi-toolkit` over HTTPS and installed `skripsi@skripsi-tools` from commit `67aee92`. `claude plugin details skripsi` listed 15 skills. |
| Skill invocation and automatic selection | Not tested | The installation inventory confirms discovery, not model behavior. |
| Word, Mendeley, Zotero, and rendered output | Not tested | Synthetic fixtures do not establish native add-in compatibility or visual fidelity. |

The validator also noted a missing license and icon for submission to Anthropic's plugin directory. Neither is required to install from this GitHub marketplace.

See the [test guide](SMOKE-TESTS.md) to repeat the checks. The [v2.0.0 test record](QA-RESULTS.md) documents the previous release.
