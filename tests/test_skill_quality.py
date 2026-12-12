import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


class SkillQualityTests(unittest.TestCase):
    def test_every_skill_has_valid_yaml_frontmatter(self):
        skills = sorted((ROOT / 'skills').glob('*/SKILL.md'))
        self.assertEqual(len(skills), 44)
        for path in skills:
            with self.subTest(skill=path.parent.name):
                text = path.read_text(encoding='utf-8')
                self.assertTrue(text.startswith('---\n'))
                _, front, _ = text.split('---', 2)
                metadata = yaml.safe_load(front)
                self.assertIsInstance(metadata, dict)
                self.assertEqual(metadata.get('name'), path.parent.name)
                self.assertRegex(metadata['name'], r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
                description = metadata.get('description', '')
                self.assertIsInstance(description, str)
                self.assertTrue(description.strip())
                self.assertLessEqual(len(description), 1024)
                self.assertNotIn('TODO', text)

    def test_relative_markdown_links_resolve(self):
        link_re = re.compile(r'\[[^\]]+\]\(([^)]+)\)')
        markdown = list((ROOT / 'skills').rglob('*.md')) + [ROOT / name for name in ('README.md', 'SKILLS.md', 'INSTALLATION.md')]
        for skill_md in markdown:
            for target in link_re.findall(skill_md.read_text(encoding='utf-8')):
                if target.startswith(('http://', 'https://', '#', 'mailto:')):
                    continue
                local = (skill_md.parent / target.split('#', 1)[0]).resolve()
                self.assertTrue(local.exists(), f'{skill_md.relative_to(ROOT)} -> {target}')

    def test_canonical_current_repository_references(self):
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        self.assertIn('wignn/Research-Toolkit', readme)
        self.assertNotIn('wignn/skripsi-toolkit', readme)


if __name__ == '__main__':
    unittest.main(verbosity=2)
