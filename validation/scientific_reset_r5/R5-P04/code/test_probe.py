import importlib.util
import unittest
from fractions import Fraction
from pathlib import Path


MODULE_PATH = Path(__file__).with_name("probe.py")


def load_probe():
    if not MODULE_PATH.exists():
        raise AssertionError("probe.py is missing; exact phase behavior is not implemented")
    spec = importlib.util.spec_from_file_location("r5_p04_probe", MODULE_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class BalanceScopePhaseTests(unittest.TestCase):
    def test_two_domain_balance_gap_is_half_squared_specialization(self):
        probe = load_probe()
        self.assertEqual(probe.balance_gap(Fraction(2, 3)), Fraction(2, 9))

    def test_reduced_objective_matches_hand_calculation(self):
        probe = load_probe()
        self.assertEqual(
            probe.reduced_objective(Fraction(1, 2), Fraction(1), Fraction(8, 9)),
            Fraction(8, 9),
        )

    def test_classifies_the_two_threshold_equalities(self):
        probe = load_probe()
        self.assertEqual(probe.classify_regime(Fraction(1), Fraction(2)), "collapsed")
        self.assertEqual(probe.classify_regime(Fraction(1), Fraction(1, 2)), "full")

    def test_returns_exact_interior_minimizer_when_square_root_is_rational(self):
        probe = load_probe()
        self.assertEqual(probe.classify_regime(Fraction(1), Fraction(8, 9)), "interior")
        self.assertEqual(probe.minimizer_x(Fraction(1), Fraction(8, 9)), Fraction(1, 2))

    def test_flags_an_incorrect_claimed_regime(self):
        probe = load_probe()
        self.assertFalse(probe.validate_regime(Fraction(1), Fraction(2), "interior"))

    def test_rejects_singular_or_negative_parameters(self):
        probe = load_probe()
        with self.assertRaises(ValueError):
            probe.classify_regime(Fraction(0), Fraction(1))
        with self.assertRaises(ValueError):
            probe.classify_regime(Fraction(1), Fraction(-1))

    def test_probe_report_covers_all_regimes_without_exact_failures(self):
        probe = load_probe()
        if not hasattr(probe, "run_probe"):
            self.fail("run_probe report behavior is not implemented")
        report = probe.run_probe()
        self.assertEqual(report["evidence"], "EXACT")
        self.assertEqual(report["counterexamples"], [])
        self.assertEqual(set(report["regimes_seen"]), {"collapsed", "full", "interior"})
        self.assertLessEqual(report["parameter_cases"], 4096)


if __name__ == "__main__":
    unittest.main()
