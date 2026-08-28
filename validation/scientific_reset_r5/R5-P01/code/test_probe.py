import importlib.util
import unittest
from fractions import Fraction
from pathlib import Path


MODULE_PATH = Path(__file__).with_name("probe.py")


def load_probe():
    if not MODULE_PATH.exists():
        raise AssertionError("probe.py is missing; period and swap behavior are not implemented")
    spec = importlib.util.spec_from_file_location("r5_p01_probe", MODULE_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class PositionalPeriodTests(unittest.TestCase):
    def test_reduces_each_frequency_to_its_least_integer_period(self):
        probe = load_probe()
        self.assertEqual(probe.component_period(0, 5), 1)
        self.assertEqual(probe.component_period(2, 6), 3)
        self.assertEqual(probe.component_period(-2, 6), 3)

    def test_combines_component_periods_by_lcm(self):
        probe = load_probe()
        self.assertEqual(probe.common_period([(1, 2), (1, 3), (2, 8)]), 12)

    def test_rejects_a_nonminimal_common_period(self):
        probe = load_probe()
        self.assertTrue(probe.is_minimal_common_period([(1, 2), (1, 3)], 6))
        self.assertFalse(probe.is_minimal_common_period([(1, 2), (1, 3)], 12))

    def test_equal_attention_weights_make_payload_swap_invariant(self):
        probe = load_probe()
        before, after = probe.swap_pair_outputs(Fraction(1, 2), 0, 1)
        self.assertEqual(before, Fraction(1, 2))
        self.assertEqual(after, Fraction(1, 2))

    def test_zero_margin_bound_is_uniform_attention(self):
        probe = load_probe()
        self.assertEqual(probe.zero_margin_mass_bound(7), Fraction(1, 7))

    def test_invalid_denominator_is_rejected(self):
        probe = load_probe()
        with self.assertRaises(ValueError):
            probe.component_period(1, 0)

    def test_probe_report_is_exact_and_bounded(self):
        probe = load_probe()
        if not hasattr(probe, "run_probe"):
            self.fail("run_probe report behavior is not implemented")
        report = probe.run_probe()
        self.assertEqual(report["evidence"], "EXACT")
        self.assertEqual(report["counterexamples"], [])
        self.assertLessEqual(report["phase_states_checked"], 65536)
        self.assertGreater(report["tuples_checked"], 0)


if __name__ == "__main__":
    unittest.main()
