#!/usr/bin/env python3
"""Offline contract checks for the three distribution routes."""
import json
import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_DIR = ROOT / '.claude-plugin'


class PluginPackagingTests(unittest.TestCase):
    def read_manifest(self, path):
        self.assertTrue(path.is_file(), f'Missing manifest: {path.name}')
        return json.loads(path.read_text(encoding='utf-8'))

    def test_manifest_is_skills_only(self):
        manifest = self.read_manifest(MANIFEST_DIR / 'plugin.json')
        self.assertEqual(set(manifest), {'name', 'version', 'description', 'author'})
        self.assertTrue(manifest['author']['name'].strip())
        self.assertEqual(manifest['name'], 'research')
        self.assertEqual(manifest['version'], '4.0.0')
        self.assertTrue(manifest['description'].strip())
        self.assertFalse((ROOT / 'hooks').exists())
        self.assertFalse((ROOT / '.mcp.json').exists())

    def test_marketplace_installs_same_root_plugin(self):
        marketplace = self.read_manifest(MANIFEST_DIR / 'marketplace.json')
        self.assertEqual(marketplace['name'], 'research-toolkit')
        self.assertTrue(marketplace.get('description', '').strip())
        self.assertTrue(marketplace['owner']['name'].strip())
        entry, = marketplace['plugins']
        self.assertEqual(entry['name'], 'research')
        self.assertEqual(entry['source'], './')
        plugin_root = (ROOT / entry['source']).resolve()
        self.assertEqual(plugin_root, ROOT)
        plugin = self.read_manifest(plugin_root / '.claude-plugin' / 'plugin.json')
        self.assertEqual(entry['name'], plugin['name'])

    def test_shared_skill_inventory(self):
        names = runpy.run_path(str(ROOT / 'install.py'))['NAMES']
        discovered = {
            path.parent.name for path in (ROOT / 'skills').glob('*/SKILL.md')
            if path.is_file()
        }
        self.assertEqual(discovered, set(names))
        self.assertTrue({'paper', 'report', 'preflight'} <= discovered, discovered)
        self.assertGreaterEqual(len(discovered), 40)


if __name__ == '__main__':
    unittest.main(verbosity=2)
