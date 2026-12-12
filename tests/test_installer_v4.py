import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class InstallerV4Tests(unittest.TestCase):
    def run_install(self, target, *args):
        return subprocess.run([sys.executable, str(ROOT / 'install.py'), '--scope', 'project', '--project-path', str(target), *args], capture_output=True, text=True)

    def test_list_and_selective_dry_run_then_install(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            listed = subprocess.run([sys.executable, str(ROOT / 'install.py'), '--list'], capture_output=True, text=True)
            self.assertEqual(listed.returncode, 0, listed.stderr)
            self.assertIn('statistical-analysis', listed.stdout)
            preview = self.run_install(target, '--skill', 'statistical-analysis', '--dry-run')
            self.assertEqual(preview.returncode, 0, preview.stderr)
            self.assertFalse((target / '.claude').exists())
            installed = self.run_install(target, '--skill', 'statistical-analysis')
            self.assertEqual(installed.returncode, 0, installed.stderr)
            self.assertTrue((target / '.claude/skills/statistical-analysis/SKILL.md').exists())
            self.assertFalse((target / '.claude/skills/paper').exists())

    def test_upgrade_backups_managed_skill_and_skips_unmanaged_conflict(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            dest = target / '.claude/skills/statistical-analysis'
            dest.mkdir(parents=True)
            (dest / 'SKILL.md').write_text('custom', encoding='utf-8')
            preview = self.run_install(target, '--upgrade', '--skill', 'statistical-analysis', '--dry-run')
            self.assertIn('SKIP CONFLICT', preview.stdout)
            self.assertEqual((dest / 'SKILL.md').read_text(encoding='utf-8'), 'custom')
            self.run_install(target, '--skill', 'statistical-analysis')
            updated = self.run_install(target, '--upgrade', '--skill', 'statistical-analysis', '--replace-conflicts')
            self.assertEqual(updated.returncode, 0, updated.stderr)
            self.assertTrue((dest / '.research-toolkit-managed').exists())
            updated = self.run_install(target, '--upgrade', '--skill', 'statistical-analysis')
            self.assertEqual(updated.returncode, 0, updated.stderr)
            backups = list((target / '.claude/research-toolkit-backups').glob('*/statistical-analysis/SKILL.md'))
            self.assertEqual(len(backups), 2)
            self.assertIn('custom', [backup.read_text(encoding='utf-8') for backup in backups])

    def test_rejects_unknown_skill(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = self.run_install(Path(tmp), '--skill', 'not-a-skill', '--dry-run')
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('Unknown skill', result.stderr)


if __name__ == '__main__':
    unittest.main(verbosity=2)
