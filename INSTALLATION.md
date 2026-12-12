# Installation and upgrades

Canonical source: `wignn/Research-Toolkit`. Review this guide before install. Use one distribution route per agent to avoid duplicate skill discovery.

## Claude Code plugin

```sh
claude plugin marketplace add wignn/Research-Toolkit
claude plugin install research@research-toolkit
```

To update, run `claude plugin marketplace update research-toolkit` followed by `claude plugin update research@research-toolkit`, then restart the session. Legacy users may retain old marketplace aliases; migrate only after the new plugin is installed and verified. Do not uninstall an existing plugin before confirming the new one loads.

## Skills CLI agents

Preview with `npx skills add wignn/Research-Toolkit --list`. Select a skill using `--skill '<name>'`, or install all with `--skill '*'`. Agent aliases are documented in README. Add `--global` for user scope and `--copy` to avoid symlinks. The upstream Skills CLI controls its own conflict behavior; preview first.

## Python standalone installer

Requires Python 3.9+ and standard library only. Preview selection:

```sh
python install.py --list
python install.py --scope project --project-path ../my-project --skill statistical-analysis --dry-run
```

Install selected skills using the same arguments without `--dry-run`. Default is user scope. `--upgrade` previews and backs up replaced managed folders in `.claude/research-toolkit-backups/<timestamp>/`. Unmanaged conflicts are skipped; `--replace-conflicts` is required to replace them. Existing unrelated skills are never touched.

```sh
python install.py --scope project --project-path ../my-project --upgrade --dry-run
python install.py --scope project --project-path ../my-project --upgrade --skill paper
```

The PowerShell wrapper accepts the same installer arguments after its own scope options. `install.ps1 -WhatIf` previews; use `-Upgrade` to replace managed versions. Review backup locations if an interrupted run reports an error.

## Rollback

Inspect the printed backup path, then manually restore the selected backed-up directory after closing the agent. Do not delete backups until the installation is verified. The installer does not automatically remove old aliases or third-party skill folders.
