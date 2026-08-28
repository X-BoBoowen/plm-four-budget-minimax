from fractions import Fraction
import unittest

import numpy as np

from a0_probe import (
    compositions,
    direct_minimax_sdp,
    exact_five_category_counterexample,
    exact_uniform_five_law,
    moment_matrix,
    rooted_mass_cap,
)


class A0ProbeTests(unittest.TestCase):
    def test_count_enumeration_sizes(self):
        self.assertEqual(len(compositions(4, 3)), 15)
        self.assertEqual(len(compositions(4, 5)), 70)

    def test_rooted_mass_cap_is_exactly_seven_sixteenths(self):
        self.assertEqual(rooted_mass_cap(4, Fraction(1, 7)), Fraction(7, 16))
        self.assertGreater(Fraction(3, 5), rooted_mass_cap(4, Fraction(1, 7)))

    def test_uniform_five_category_law_has_exact_one_sixteenth_ratio(self):
        p, counts, weights = exact_uniform_five_law()
        s = moment_matrix(p, counts, weights)
        m = np.diag(p) - np.outer(p, p)
        self.assertLess(np.max(np.abs(s - m / 16.0)), 1e-14)

    def test_direct_sdp_replays_uniform_optimum(self):
        result = direct_minimax_sdp(np.full(5, 0.2))
        self.assertIn(result["status"], {"optimal", "optimal_inaccurate"})
        self.assertLess(abs(result["value"] - 1.0 / 16.0), 2e-6)
        self.assertLess(result["simplex_residual"], 2e-6)
        self.assertLess(result["psd_residual"], 2e-6)

    def test_five_category_counterexample_has_exact_primal_dual_certificate(self):
        cert = exact_five_category_counterexample()
        self.assertEqual(sum(cert["weights"]), Fraction(1))
        self.assertEqual(cert["primal_moment"], cert["scaled_mass_matrix"])
        self.assertEqual(cert["dual_trace"], Fraction(1))
        self.assertEqual(min(cert["dual_losses"]), cert["value"])
        self.assertEqual(cert["value"], Fraction(263, 1824))
        self.assertEqual(cert["value"] - Fraction(1, 7), Fraction(17, 12768))
        self.assertEqual(cert["active_loss_count"], 10)


if __name__ == "__main__":
    unittest.main()
