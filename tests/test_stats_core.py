import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / 'skills/statistical-analysis/scripts/stats_core.py'
spec = importlib.util.spec_from_file_location('stats_core', SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class StatsCoreTests(unittest.TestCase):
    def test_independent_known_difference_and_interval(self):
        result = module.analyze([1, 2, 3], [2, 3, 4])
        self.assertEqual(result['difference_second_minus_first'], 1)
        self.assertEqual(result['ci95'], [-1.2665945086553672, 3.266594508655367])
        self.assertAlmostEqual(result['cohens_d'], 1)

    def test_paired_known_difference(self):
        result = module.analyze([10, 20, 30], [11, 21, 31], paired=True)
        self.assertEqual(result['mean_difference_second_minus_first'], 1)
        self.assertEqual(result['ci95'], [1, 1])
        self.assertEqual(result['cohens_dz'], None)

    def test_rejects_pair_length_mismatch(self):
        with self.assertRaisesRegex(ValueError, 'equal lengths'):
            module.analyze([1, 2], [2], paired=True)


if __name__ == '__main__':
    unittest.main(verbosity=2)
