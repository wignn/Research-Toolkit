#!/usr/bin/env python3
"""Install or upgrade only bundled Claude Code skills; no network or external commands."""
import argparse
import shutil
import sys
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path

NAMES = ('unsika-thesis','thesis-consistency-auditor','performance-benchmarking',
         'indonesian-academic-writing','research-integrity','thesis-defense',
         'docx-precision-editor','document-format-auditor','document-visual-qa',
         'thesis-revision-manager','document-template-engine','academic-table-designer',
         'academic-slide-designer','document-diff','citation-field-preservation','preflight',
         'paper','report')


CONFLICT_PRONE_NAMES = {'paper', 'report'}
OWNER_MARKER = '.research-toolkit-managed'


def linked(path):
    # Windows directory junctions are reparse points; reject as well as symlinks.
    if path.is_symlink():
        return True
    try:
        return bool(getattr(path.lstat(), 'st_file_attributes', 0) & 0x400)
    except FileNotFoundError:
        return False


def safe_dir(path):
    if linked(path) or (path.exists() and not path.is_dir()):
        raise ValueError(f'Unsafe/non-directory path: {path}')


def validate_source(src):
    for name in NAMES:
        d = src / name
        safe_dir(d)
        if not (d / 'SKILL.md').is_file():
            raise ValueError(f'Missing entrypoint: {d}')
        if any(linked(p) for p in d.rglob('*')):
            raise ValueError(f'Link in source skill: {d}')


def install(src, base, upgrade=False, dry_run=False, replace_conflicting_skills=False):
    validate_source(src)
    cfg = base / '.claude'
    dst = cfg / 'skills'
    backups = cfg / 'thesis-skill-backups'
    for p in (cfg,dst,backups):
        safe_dir(p)
    for name in NAMES:
        safe_dir(dst/name)
        if (dst/name).exists() and (src/name).resolve() == (dst/name).resolve():
            raise ValueError(f'Source and target coincide: {name}')
    actions = []
    for name in NAMES:
        target = dst/name
        marker = target/OWNER_MARKER
        if not target.exists():
            action = 'INSTALL'
        elif not upgrade:
            action = 'SKIP'
        elif (name in CONFLICT_PRONE_NAMES and not replace_conflicting_skills
              and (linked(marker) or not marker.is_file())):
            action = 'SKIP CONFLICT'
        else:
            action = 'UPGRADE'
        actions.append((name, action))
    print(f'Target: {dst}')
    for name,action in actions:
        print(f'{action}: {name}')
    if dry_run:
        print('Dry run: no changes.')
        return
    dst.mkdir(parents=True,exist_ok=True)
    backup_dir = None
    if any(a=='UPGRADE' for _,a in actions):
        stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'-'+uuid.uuid4().hex[:8]
        backup_dir=backups/stamp
        backup_dir.mkdir(parents=True,exist_ok=False)
        print(f'Backups: {backup_dir}')
    # Stage outside discovery directory; rename on same filesystem. Roll back failed item.
    with tempfile.TemporaryDirectory(prefix='thesis-skill-stage-',dir=cfg) as t:
        stage=Path(t)
        for name,action in actions:
            if action in ('SKIP', 'SKIP CONFLICT'): continue
            target=dst/name
            staged=stage/name
            safe_dir(target)
            if (action=='INSTALL' and target.exists()) or (action=='UPGRADE' and not target.exists()):
                raise RuntimeError(f'Target changed during install: {target}')
            shutil.copytree(src/name,staged)
            if name in CONFLICT_PRONE_NAMES:
                (staged/OWNER_MARKER).write_text('Research Toolkit standalone installer\n', encoding='utf-8')
            prior=None
            if action=='UPGRADE':
                prior=backup_dir/name
                target.rename(prior)
            try:
                staged.rename(target)
            except BaseException:
                if prior is not None and not target.exists():
                    prior.rename(target)
                raise
            print(f'Completed: {name}')
    print('Reopen Claude Code. Backups are not deleted automatically.')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--scope',choices=['user','project'],default='user')
    p.add_argument('--project-path',type=Path,default=Path.cwd())
    p.add_argument('--upgrade',action='store_true',help='Replace bundled skill directories, keeping original folders in a timestamped backup.')
    p.add_argument('--dry-run',action='store_true',help='Preview only, no filesystem changes.')
    p.add_argument('--replace-conflicting-skills', action='store_true', help='With --upgrade, back up and replace existing paper/report skills not installed by this installer.')
    a=p.parse_args()
    if a.replace_conflicting_skills and not a.upgrade:
        p.error('--replace-conflicting-skills requires --upgrade')
    try:
        base=Path.home() if a.scope=='user' else a.project_path
        if not base.is_dir(): raise ValueError('Project/home directory must exist.')
        install(Path(__file__).resolve().parent/'skills',base.resolve(),a.upgrade,a.dry_run,a.replace_conflicting_skills)
    except (OSError,ValueError,RuntimeError) as exc:
        print(f'Error: {exc}',file=sys.stderr)
        print('Any completed earlier items remain installed; inspect the printed backup path before retrying.',file=sys.stderr)
        return 2
    return 0

if __name__=='__main__': sys.exit(main())
