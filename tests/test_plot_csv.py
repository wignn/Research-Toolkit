import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'skills/scientific-visualization/scripts/plot_csv.py'
spec = importlib.util.spec_from_file_location('plot_csv', SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class PlotCsvTests(unittest.TestCase):
    def test_loads_group_means_and_uncertainty(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'data.csv'
            path.write_text('condition,mean,ci\nA,2,0.2\nB,3,0.3\n', encoding='utf-8')
            result = module.load_groups(path, 'condition', 'mean', 'ci')
            self.assertEqual(result['B'], [(3.0, 0.3)])

    def test_cli_exports_svg_pdf_and_png(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data = root / 'data.csv'
            data.write_text('condition,mean,ci\nA,2,0.2\nB,3,0.3\n', encoding='utf-8')
            for extension in ('svg', 'pdf', 'png'):
                output = root / f'figure.{extension}'
                result = subprocess.run([sys.executable, str(SCRIPT), str(data), '--group', 'condition', '--value', 'mean', '--error', 'ci', '--y-label', 'Outcome', '--output', str(output)], capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertGreater(output.stat().st_size, 0)

    def test_rejects_missing_category(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'data.csv'
            path.write_text('condition,mean\n,2\n', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Missing group'):
                module.load_groups(path, 'condition', 'mean')


if __name__ == '__main__':
    unittest.main(verbosity=2)
