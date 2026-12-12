# Research Toolkit v4.0.0

Research Toolkit provides 44 focused agent skills for literature discovery, research design, data quality and statistics, scientific writing and review, journal submission, thesis workflows, and document preservation. Install as a Claude Code plugin or install selected skills for Antigravity, Codex, Cursor, Gemini CLI, or OpenCode. Skills default to Indonesian where relevant and support professional academic English when requested. Provide current official guidelines for institution-specific checks.

The toolkit is offline-first. Metadata verification can optionally query Crossref, OpenAlex, and Semantic Scholar; the latter is opportunistic and may be unavailable. Provider metadata does not establish that a paper supports a claim. Python utilities use only the standard library unless a skill documents otherwise. Outputs require researcher verification.

## Install from GitHub

### Claude Code plugin

Run these commands in your terminal:

```powershell
claude plugin marketplace add wignn/Research-Toolkit
claude plugin install research@research-toolkit
```

Start a new Claude Code session in your thesis project. Run `/research:thesis-defense` to practice for a defense, or choose a skill from the list below.

On Claude Code 2.1.275 or later, you can also install from inside a session:

```text
/plugin install research --marketplace wignn/Research-Toolkit
```

To update the plugin, run the following commands, then restart Claude Code:

```powershell
claude plugin marketplace update research-toolkit
claude plugin update research@research-toolkit
```

### Migrate from Skripsi Toolkit

Version 3 changes the plugin ID. If `skripsi@skripsi-tools` is already installed, wait for version 3 to reach the marketplace, then run:

```powershell
claude plugin marketplace update skripsi-tools
claude plugin install research@skripsi-tools
claude plugin uninstall skripsi@skripsi-tools
```

Remove the old plugin only after the new one installs. If you installed it at project or local scope, pass the same `--scope` to both install and uninstall. Restart Claude Code and replace the old `/skripsi:` prefix with `/research:` in saved prompts. For v4, use the canonical `research-toolkit` marketplace and `wignn/Research-Toolkit` source. Historical aliases may still be required to update or uninstall an older installation. Standalone existing skill names remain available.

Use one installation method at a time. If you are switching from the standalone version, back up and move this toolkit's old skill folders out of the active `.claude/skills` directories. Leave unrelated skills in place.

### Antigravity, Codex, and other agents

With Node.js and `npx` installed, run this from your thesis project to preview the available skills:

```sh
npx skills add wignn/Research-Toolkit --list
```

Install all skills for your agent. Run only the row you need:

| Agent | Project installation |
| --- | --- |
| Antigravity (AGY) | `npx skills add wignn/Research-Toolkit --skill '*' -a antigravity` |
| Codex | `npx skills add wignn/Research-Toolkit --skill '*' -a codex` |
| Cursor | `npx skills add wignn/Research-Toolkit --skill '*' -a cursor` |
| Gemini CLI | `npx skills add wignn/Research-Toolkit --skill '*' -a gemini-cli` |
| OpenCode | `npx skills add wignn/Research-Toolkit --skill '*' -a opencode` |

To install only one skill, replace `'*'` with its name, such as `preflight`. Add `--global` to install outside the current project or `--copy` to copy files instead of using symlinks. To test an unpublished checkout, replace `wignn/Research-Toolkit` with the path to that checkout. See the [Skills CLI agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) for other targets.

Start a fresh session and ask the agent to use the skill by name, for example: “Use the `preflight` skill to review `naskah/Proposal.docx` before sempro. Do not edit it.” The `/research:…` commands below are specific to the Claude Code plugin. Standalone installation does not install a native plugin or document tools for another agent.

## Examples

**Draft a paper from research notes.** Supply methods, results, references, and any author instructions you want the draft to follow.

```text
/research:paper Draft a conference paper from methods.md, results.csv, and references.bib. Follow venue-outline.md. Mark claims with missing evidence and leave unverified references unresolved.
```

**Write a system test report.** Supply the test setup and logs or measurements.

```text
/research:report Use test-plan.md and latency.csv to draft a report for the engineering team. Separate measured results, interpretation, and recommendations. Flag any scenario that was not run.
```

Both skills return a Markdown draft in chat. They do not export Word, PDF, or LaTeX files.

**Review a proposal before sempro.** Use preflight to check whether the methods and planned measurements answer the research questions. It also reviews format and citations when the necessary sources are available.

```text
/research:preflight Review naskah/Proposal.docx before sempro. Use the guidelines in pedoman/. List the most important fixes and tell me what you could not check. Do not edit the proposal.
```

**Check UNSIKA requirements.** Provide the manuscript and the guidelines your program uses.

```text
/research:unsika-thesis Audit naskah/Proposal.docx against the guidelines in pedoman/. Do not edit the file. For each finding, give its location and cite the applicable rule.
```

**Revise a Word document with live Mendeley citations.** Name the section to edit and specify a separate output file.

```text
/research:docx-precision-editor Revise Chapter 1 using revisi/dosen.md. Save a new copy as naskah/Proposal-revised.docx. Preserve Mendeley citations, the table of contents, and numbering. State which checks could not be run.
```

**Practice for a proposal defense.** Use the proposal you intend to present.

```text
/research:thesis-defense Read naskah/Proposal.docx and ask one question about my method. Wait for my answer before giving feedback or asking the next question.
```

## Skill reference

| Plugin command | Use it to |
| --- | --- |
| `/research:paper` | Draft a paper from supplied methods, results, and references. |
| `/research:report` | Draft a technical report that separates observations, interpretation, and recommendations. |
| `/research:preflight` | Review a proposal before sempro and get a prioritized list of fixes and unverified checks. |
| `/research:unsika-thesis` | Check an UNSIKA Informatics manuscript against supplied guidelines. |
| `/research:thesis-consistency-auditor` | Trace research questions through methods, metrics, results, and conclusions. |
| `/research:performance-benchmarking` | Plan or review performance experiments, including baselines, workloads, and repeated runs. |
| `/research:research-integrity` | Check whether a cited source actually supports a claim. |
| `/research:indonesian-academic-writing` | Edit Indonesian academic prose while preserving figures and the scope of claims. |
| `/research:thesis-revision-manager` | Track supervisor and examiner feedback, planned changes, and evidence of completion. |
| `/research:docx-precision-editor` | Edit specific parts of a DOCX and save the revision as a new file. |
| `/research:citation-field-preservation` | Check live citations, tables of contents, bookmarks, and cross-references before or after a Word edit. |
| `/research:document-format-auditor` | Check margins, styles, and numbering against supplied formatting rules. |
| `/research:document-diff` | Compare the text, structure, or rendered pages of two document versions. |
| `/research:document-visual-qa` | Render a document and inspect it for clipping, overflow, and layout shifts. |
| `/research:document-template-engine` | Map a manuscript to a template while preserving its structure and Word fields. |
| `/research:academic-table-designer` | Build editable academic tables with clear units and treatment of missing data. |
| `/research:academic-slide-designer` | Prepare seminar or defense slides based on the manuscript. |
| `/research:thesis-defense` | Practice answering examiner questions based on a thesis or proposal. |
| `/research:literature-review` | Run a bounded, documented evidence synthesis. |
| `/research:literature-matrix` | Build a source-traceable comparison matrix. |
| `/research:research-gap-analyzer` | Test candidate research gaps against the scoped evidence set. |
| `/research:novelty-checker` | Audit novelty claims and counterexamples. |
| `/research:statistical-analysis` | Select and report analyses with design and assumption checks. |
| `/research:scientific-visualization` | Design truthful, accessible scientific figures. |
| `/research:claim-evidence-auditor` | Trace claims to citations, data, and outputs. |
| `/research:thesis-to-journal` | Map a thesis into a venue-appropriate paper draft. |
| `/research:journal-finder` | Compare publication venues using sourced scope and requirements. |
| `/research:peer-review` | Review a manuscript with evidence-linked recommendations. |
| `/research:submission-preflight` | Check a package against current supplied venue requirements. |

### Capability and limitations

| Capability | Included support | Limit |
| --- | --- | --- |
| Literature synthesis and citation matrix | Workflow guidance; BibTeX common-field CSV export | Not a full-text search service; RIS content needs an appropriate manager/exporter |
| DOI metadata | Syntax check; optional Crossref/OpenAlex/Semantic Scholar HTTP lookup | Requires network for provider validation; Semantic Scholar may be unavailable; metadata does not prove claim support |
| Statistics | CSV data audit and descriptive summaries; separate paired/independent mean-difference estimates and 95% intervals | Pure-Python helper does not calculate p-values or assess assumptions; inferential work requires reviewed methods/tooling |
| Scientific charts | Tested CSV category-mean plotting script exports SVG/PDF/PNG with explicit uncertainty bars | Requires optional Matplotlib installation; no automatic statistical transformation or figure-caption inference |
| Documents | Existing document skills cover DOCX, PDF, Markdown, LaTeX workflows | Toolkit does not itself create DOCX/PDF/LaTeX in chat; renderer, Word, citation manager, and templates are external |
| Agent routes | Claude plugin, Python standalone installer; Skills CLI instructions for Codex, Cursor, Gemini CLI, Antigravity, OpenCode | Native plugin/installer behavior for each third-party agent is not tested here |

### Utility examples

```sh
python tools/research_toolkit.py dataset-audit data.csv --id record_id
python tools/research_toolkit.py literature-matrix references.bib > matrix.csv
python tools/research_toolkit.py doi-check 10.1000/example --offline
python tools/research_toolkit.py doi-check 10.1000/example
python tools/research_toolkit.py summarize results.csv --group condition --metric outcome
python skills/statistical-analysis/scripts/stats_core.py control.json treatment.json --paired
```

## Local installation

**Try the plugin for one session.** From the package folder, run `claude --plugin-dir .`. To load it from another working directory, replace `.` with the absolute path to the package, in quotes if needed.

**Install standalone skills.** Download or clone this repository, then open a terminal in the package folder. The installer requires Python 3.9 or newer. Use `py -3` on Windows if `python` is unavailable, or `python3` on macOS and Linux.

```powershell
python install.py --list
python install.py --dry-run
python install.py --skill statistical-analysis --dry-run
python install.py --skill statistical-analysis
```

By default, the installer copies all skills into `~/.claude/skills` and skips existing directories. Use `--skill <name>` repeatedly for selective installation and `--list` to display available skills. For a project-only installation, add `--scope project --project-path "PATH_TO_PROJECT"`. Start a new session and run the standalone commands without the `research:` prefix, for example `/thesis-defense`.

To update standalone skills, close Claude Code, preview with `python install.py --upgrade --dry-run`, and run `python install.py --upgrade` with the same scope. The installer moves replaced folders into `.claude/research-toolkit-backups/` for that scope. If the update stops midway, check the backup and installed folders before retrying.

If an existing skill was not installed by this toolkit, `--upgrade` reports `SKIP CONFLICT` and leaves it in place. To replace it deliberately, preview with `python install.py --upgrade --skill paper --replace-conflicts --dry-run`, then repeat without `--dry-run`. The original goes into the same backup directory.

## Document requirements and testing

The toolkit does not install Word, LibreOffice, Mendeley, Zotero, or MCP servers. Visual review requires a document renderer. A DOCX structure check can detect missing fields, but it cannot confirm that a live citation still works in Word. Test the revised copy in Word with the add-in you actually use.

- [Project instructions example](examples/CLAUDE.md): source material, editing scope, and document checks.
- [Test guide](SMOKE-TESTS.md): synthetic fixtures and steps for repeating the checks.
- [v4.0.0 QA results](QA-RESULTS-v4.0.md): executed checks and known limits.
- [Installation guide](INSTALLATION.md): selection, preview, upgrade, backup, and conflict behavior.
- [Skill index](SKILLS.md): complete capability matrix and routing.
- [v3.0.0 test results](QA-RESULTS-v3.0.md): prior release evidence.

Two helper scripts are optional. [`summarize_runs.py`](skills/performance-benchmarking/scripts/summarize_runs.py) computes descriptive statistics across runs. [`docx_guard.py`](skills/docx-precision-editor/references/guard-usage.md) checks DOCX structure and requires `lxml`. Its text replacement supports only a unique, plain-text match; use an appropriate Word editor for more complex changes.
