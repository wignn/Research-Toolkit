# Skripsi Local Plugin Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make the existing 15 skills available as a local Claude Code plugin without changing standalone installation behavior.

**Architecture:** The package root doubles as the plugin root. Claude Code and `install.py` use the same root `skills/` directory, with no generated copy or alternate skill source.

**Tech Stack:** Claude Code CLI, JSON manifest, Python 3.9+ standard library for packaging checks, Markdown; existing DOCX smoke tests additionally require `lxml`.

**Spec:** `V2.1-DESIGN.md`

## Global Constraints

- Plugin name `skripsi`, version `2.1.0`; retain all 15 skills and accompanying assets.
- No new hooks, mandatory MCP, routing command, or publication. No active-installation changes. Add a catalog named `skripsi-tools` with `skripsi` at source `./` and document the GitHub `OWNER/REPO` install route; test the same catalog via its local directory and a temporary Claude config. Do not create a test Git commit or claim this exercises remote cloning.
- Use synthetic inputs and isolated configuration. Do not run paid evaluations without separate approval.
- Do not create commits: this workspace is not a Git repository and no commit was requested.

## Review Focus

- Namespace and version match the documented commands and release.
- An extra or missing skill in the plugin cannot silently diverge from the standalone installer.
- No executable hook or MCP server is needed; the marketplace entry resolves to the same manifest and skill tree.
- Explicit invocation and automatic selection are measured separately; global skills cannot mask missing plugin discovery.
- Attempts to test on Windows or without model access distinguish what passed from what never ran.

### Task 1: Package the existing skill tree and document both routes

**Files:** Create `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `tests/test_plugin_packaging.py`, `QA-RESULTS-v2.1.md`. Modify `README.md` and `SMOKE-TESTS.md`. Leave `install.py`, `install.ps1`, and `skills/` unchanged.

**Interfaces:** `install.py` exposes `NAMES` for the existing standalone set. `.claude-plugin/plugin.json` defines `name`, `version`, `description`, and `author` metadata; `skills/<name>/SKILL.md` is discovered by the standard plugin layout.

- [ ] Add `tests/test_plugin_packaging.py` using `unittest`. `test_manifest_is_skills_only` asserts JSON keys are exactly `name`, `version`, `description`, `author`, the first two values are `skripsi` and `2.1.0`, the description is nonempty, and root `hooks/` and `.mcp.json` are absent. `test_marketplace_installs_same_root_plugin` asserts the catalog name is `skripsi-tools`, its single entry is named `skripsi` and resolves to the root manifest via `./`. `test_shared_skill_inventory` asserts the direct skill folders containing `SKILL.md` match `NAMES` and that there are 15, loading `NAMES` by absolute path or by parsing the installer with the standard library (works with Python `-I`).
- [ ] Run `py -3 -I tests/test_plugin_packaging.py` from the package root. Expect the new manifest check to fail because `.claude-plugin/plugin.json` does not exist, not because of an import or environment error.
- [ ] Add the minimal manifest with the exact name/version above and a description of the Indonesian thesis and document suite. Do not add hook or manifest component declarations; use the existing standard `skills/` path.
- [ ] Update `README.md` with the new release heading; document `claude plugin validate . --strict`, `claude --plugin-dir .` from the package root, `/skripsi:thesis-defense` versus `/thesis-defense`, and using only one installation route. Keep the existing standalone steps. Say the local plugin flag applies to the session, not a persistent global installation.
- [ ] Extend `SMOKE-TESTS.md` with an isolated two-route check: point `CLAUDE_CONFIG_DIR` at a fresh temporary directory; launch from an empty workspace for the plugin route and from a separate temporary project populated by the existing standalone installer for the other route. Check explicit command discovery, including the namespace. Test automatic selection in fresh sessions with positive prompts for `document-format-auditor` (“Cek margin Bab II tanpa mengedit”) and citation preservation (“Rapikan paragraf tanpa mengubah sitasi Mendeley yang masih aktif”), then a negative prompt (“Buat contoh tabel nilai fiktif untuk latihan Markdown”) that should not load the document format auditor or citation preservation. Use only synthetic inputs and judge actual skill activation, not the model's claim. Record any overlap with sibling skills rather than treating additional relevant activations as failures.
- [ ] Run `py -3 -I tests/test_plugin_packaging.py`, `py -3 -I tests/smoke_test.py`, and `claude plugin validate . --strict`. Expect three passing packaging tests, the existing eight passing smoke tests, and strict validation exit code zero; report actual output if different. Attempt isolated offline discovery only if supported by the local CLI. If explicit execution or automatic routing needs a model request that isn't separately authorized, do not run it and mark it `NOT RUN`; include manual steps rather than inventing coverage.
- [ ] Write `QA-RESULTS-v2.1.md` with observed results, Windows/CLI/Python versions, and checks not run. Keep the v2.0 evidence in `QA-RESULTS.md` as historical. Review the final files for unrequested changes to installers, skill content, or user settings.
