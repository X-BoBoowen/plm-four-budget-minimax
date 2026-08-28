from fractions import Fraction as F
import sys
from pathlib import Path
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

from independent_replay import replay_directly  # noqa: E402


class IndependentReplayTests(unittest.TestCase):
    def test_direct_coordinate_replay_recovers_n4(self):
        report = replay_directly(4)
        self.assertTrue(report["all_constraints"])
        self.assertEqual(report["a"], F(3, 25))
        self.assertEqual(report["c"], F(263, 1824))
        self.assertEqual(report["active_orbits"], (1, 2))

    def test_readable_n5_and_n6_instances(self):
        for n in (5, 6):
            report = replay_directly(n)
            self.assertTrue(report["all_constraints"])
            self.assertEqual(report["minimum_dual_residual"], 0)
            self.assertGreater(report["threshold_gap"], 0)

    def test_direct_replay_has_exact_zero_residuals(self):
        report = replay_directly(9)
        self.assertEqual(report["trace_residual"], 0)
        self.assertEqual(report["primal_a_residual"], 0)
        self.assertEqual(report["primal_b_residual"], 0)


if __name__ == "__main__":
    unittest.main()
