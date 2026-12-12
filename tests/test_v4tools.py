import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'tools' / 'research_toolkit.py'


class V4ToolTests(unittest.TestCase):
    def run_tool(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True)

    def test_dataset_audit_reports_missing_and_duplicate_rows(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'data.csv'
            path.write_text('id,value\n1,2.5\n1,\n2,4\n', encoding='utf-8')
            result = self.run_tool('dataset-audit', path, '--id', 'id')
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report['rows'], 3)
            self.assertEqual(report['duplicate_ids']['count'], 1)
            self.assertEqual(report['missing_by_column']['value'], 1)

    def test_literature_matrix_preserves_bibtex_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'refs.bib'
            path.write_text('@article{key, title={A Study}, author={Doe, Jane}, year={2024}, doi={10.1234/ABC}}', encoding='utf-8')
            result = self.run_tool('literature-matrix', path)
            self.assertEqual(result.returncode, 0, result.stderr)
            rows = list(csv.DictReader(result.stdout.splitlines()))
            self.assertEqual(rows[0]['key'], 'key')
            self.assertEqual(rows[0]['doi'], '10.1234/ABC')

    def test_literature_matrix_parses_ris_records(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'refs.ris'
            path.write_text('TY  - JOUR\nTI  - A RIS Study\nAU  - Doe, Jane\nPY  - 2023\nDO  - 10.5555/example\nER  -\n', encoding='utf-8')
            result = self.run_tool('literature-matrix', path)
            self.assertEqual(result.returncode, 0, result.stderr)
            row = next(csv.DictReader(result.stdout.splitlines()))
            self.assertEqual(row['title'], 'A RIS Study')
            self.assertEqual(row['doi'], '10.5555/example')

    def test_claim_check_detects_numeric_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / 'r.csv'
            data.write_text('metric,value\naccuracy,0.95\n', encoding='utf-8')
            result = self.run_tool('verify-number', data, '--column', 'value', '--expected', '0.9')
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('mismatch', result.stderr.lower())

    def test_doi_syntax_validation_does_not_require_network(self):
        good = self.run_tool('doi-check', '10.1000/xyz.1', '--offline')
        bad = self.run_tool('doi-check', 'not-a-doi', '--offline')
        self.assertEqual(good.returncode, 0, good.stderr)
        self.assertNotEqual(bad.returncode, 0)


if __name__ == '__main__':
    unittest.main(verbosity=2)
