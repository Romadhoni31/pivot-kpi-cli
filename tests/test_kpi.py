import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import kpi

class KpiTest(unittest.TestCase):
    def test_pareto_and_delta(self):
        rows = [{'cat': 'A', 'rev': 80}, {'cat': 'B', 'rev': 20}]
        tbl = kpi.pareto_table(rows, 'cat', 'rev')
        self.assertEqual(tbl[0]['cat'], 'A')
        self.assertAlmostEqual(tbl[0]['cum_pct'], 80.0)
        d = kpi.period_delta(120, 100)
        self.assertAlmostEqual(d['delta_pct'], 20.0)

if __name__ == '__main__':
    unittest.main()
