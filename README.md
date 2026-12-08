# Skripsi Toolkit

Skripsi Toolkit is a collection of 15 Claude Code skills for reviewing thesis proposals, planning experiments, editing Word manuscripts, and preparing for a defense. The skills respond in Indonesian by default. For a university-specific review, provide the current official guidelines; the toolkit does not include them.

## Install from GitHub

Run these commands in your terminal:

```powershell
claude plugin marketplace add wignn/skripsi-toolkit
claude plugin install skripsi@skripsi-tools
```

Start a new Claude Code session in your thesis project. Run `/skripsi:thesis-defense` to practice for a defense, or choose a skill from the list below.

On Claude Code 2.1.275 or later, you can also install from inside a session:

```text
/plugin install skripsi --marketplace wignn/skripsi-toolkit
```

To update the plugin, run the following commands, then restart Claude Code:

```powershell
claude plugin marketplace update skripsi-tools
claude plugin update skripsi@skripsi-tools
```

Use one installation method at a time. If you are switching from the standalone version, back up and move this toolkit's old skill folders out of the active `.claude/skills` directories. Leave unrelated skills in place.

## Examples

**Audit a proposal without changing it.** Provide the manuscript and the guidelines your program uses.

```text
/skripsi:unsika-thesis Audit naskah/Proposal.docx against the guidelines in pedoman/. Do not edit the file. For each finding, give its location and cite the applicable rule.
```

**Revise a Word document with live Mendeley citations.** Name the section to edit and specify a separate output file.

```text
/skripsi:docx-precision-editor Revise Chapter 1 using revisi/dosen.md. Save a new copy as naskah/Proposal-revised.docx. Preserve Mendeley citations, the table of contents, and numbering. State which checks could not be run.
```

**Practice for a proposal defense.** Use the proposal you intend to present.

```text
/skripsi:thesis-defense Read naskah/Proposal.docx and ask one question about my method. Wait for my answer before giving feedback or asking the next question.
```

## Skill reference

| Plugin command | Use it to |
| --- | --- |
| `/skripsi:unsika-thesis` | Check an UNSIKA Informatics manuscript against supplied guidelines. |
| `/skripsi:thesis-consistency-auditor` | Trace research questions through methods, metrics, results, and conclusions. |
| `/skripsi:performance-benchmarking` | Plan or review performance experiments, including baselines, workloads, and repeated runs. |
| `/skripsi:research-integrity` | Check whether a cited source actually supports a claim. |
| `/skripsi:indonesian-academic-writing` | Edit Indonesian academic prose while preserving figures and the scope of claims. |
| `/skripsi:thesis-revision-manager` | Track supervisor and examiner feedback, planned changes, and evidence of completion. |
| `/skripsi:docx-precision-editor` | Edit specific parts of a DOCX and save the revision as a new file. |
| `/skripsi:citation-field-preservation` | Check live citations, tables of contents, bookmarks, and cross-references before or after a Word edit. |
| `/skripsi:document-format-auditor` | Check margins, styles, and numbering against supplied formatting rules. |
| `/skripsi:document-diff` | Compare the text, structure, or rendered pages of two document versions. |
| `/skripsi:document-visual-qa` | Render a document and inspect it for clipping, overflow, and layout shifts. |
| `/skripsi:document-template-engine` | Map a manuscript to a template while preserving its structure and Word fields. |
| `/skripsi:academic-table-designer` | Build editable academic tables with clear units and treatment of missing data. |
| `/skripsi:academic-slide-designer` | Prepare seminar or defense slides based on the manuscript. |
| `/skripsi:thesis-defense` | Practice answering examiner questions based on a thesis or proposal. |

## Local installation

**Try the plugin for one session.** From the package folder, run `claude --plugin-dir .`. To load it from another working directory, replace `.` with the absolute path to the package, in quotes if needed.

**Install standalone skills.** Download or clone this repository, then open a terminal in the package folder. The installer requires Python 3.9 or newer. Use `py -3` on Windows if `python` is unavailable, or `python3` on macOS and Linux.

```powershell
python install.py --dry-run
python install.py
```

By default, the installer copies skills into `~/.claude/skills` and skips existing directories. For a project-only installation, add `--scope project --project-path "PATH_TO_PROJECT"`. Start a new session and run the standalone commands without the `skripsi:` prefix, for example `/thesis-defense`.

To update standalone skills, close Claude Code, preview with `python install.py --upgrade --dry-run`, and run `python install.py --upgrade` with the same scope. The installer moves replaced folders into `.claude/thesis-skill-backups/` for that scope. If the update stops midway, check the backup and installed folders before retrying.

## Document requirements and testing

The toolkit does not install Word, LibreOffice, Mendeley, Zotero, or MCP servers. Visual review requires a document renderer. A DOCX structure check can detect missing fields, but it cannot confirm that a live citation still works in Word. Test the revised copy in Word with the add-in you actually use.

- [Project instructions example](examples/CLAUDE.md): source material, editing scope, and document checks.
- [Test guide](SMOKE-TESTS.md): synthetic fixtures and steps for repeating the checks.
- [v2.1.0 test results](QA-RESULTS-v2.1.md): what was verified and what was not.

Two helper scripts are optional. [`summarize_runs.py`](skills/performance-benchmarking/scripts/summarize_runs.py) computes descriptive statistics across runs. [`docx_guard.py`](skills/docx-precision-editor/references/guard-usage.md) checks DOCX structure and requires `lxml`. Its text replacement supports only a unique, plain-text match; use an appropriate Word editor for more complex changes.
