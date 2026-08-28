from fractions import Fraction as F
import sys
from pathlib import Path
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

from exact_family import (  # noqa: E402
    a_mode_norm2,
    b_mode_norm2,
    candidate_parameters,
    floating_diagnostics,
    invariant_mass_eigenvalues,
    orbit_moment_eigenvalues,
    orbit_loss,
    verify_candidate,
)


class OrbitReductionTests(unittest.TestCase):
    def test_mass_matrix_has_the_two_claimed_eigenvalues(self):
        self.assertEqual(
            invariant_mass_eigenvalues(4, F(3, 25)),
            (F(3, 25), F(39, 125)),
        )

    def test_count_mode_norms_depend_only_on_s_and_h(self):
        self.assertEqual(a_mode_norm2(4, 2, 2), F(1, 16))
        self.assertEqual(b_mode_norm2(4, 2, F(3, 25)), F(1, 2000))

    def test_h_equals_s_is_the_fixed_s_minimum(self):
        n, s = 7, 4
        minimum = a_mode_norm2(n, s, s)
        for h in range(s, s * s + 1):
            self.assertGreaterEqual(a_mode_norm2(n, s, h), minimum)

    def test_n4_dual_replays_both_active_orbits(self):
        n, a = 4, F(3, 25)
        u, v, c = F(175, 76), F(125, 228), F(263, 1824)
        self.assertEqual(orbit_loss(n, 1, a, u, v), c)
        self.assertEqual(orbit_loss(n, 2, a, u, v), c)
        self.assertTrue(all(orbit_loss(n, s, a, u, v) >= c for s in range(n + 1)))

    def test_n4_primal_orbit_moments_match_c_times_mass(self):
        n, a = 4, F(3, 25)
        x, c = F(322, 475), F(263, 1824)
        lam_a, lam_b = orbit_moment_eigenvalues(n, a, {1: x, 2: 1 - x})
        mass_a, mass_b = invariant_mass_eigenvalues(n, a)
        self.assertEqual(lam_a, c * mass_a)
        self.assertEqual(lam_b, c * mass_b)

    def test_candidate_exactly_recovers_the_a0_certificate(self):
        p = candidate_parameters(4)
        self.assertEqual(p["a"], F(3, 25))
        self.assertEqual(p["b"], F(13, 25))
        self.assertEqual(p["u"], F(175, 76))
        self.assertEqual(p["v"], F(125, 228))
        self.assertEqual(p["c"], F(263, 1824))
        self.assertEqual(p["x1"], F(322, 475))
        self.assertEqual(p["x2"], F(153, 475))

    def test_lowest_degree_continuation_is_locked_at_n5(self):
        p = candidate_parameters(5)
        self.assertEqual(p["a"], F(29, 375))
        self.assertEqual(p["b"], F(46, 75))
        self.assertEqual(p["x1"], F(103, 132))
        self.assertEqual(p["x2"], F(29, 132))
        self.assertEqual(p["u"], F(24375, 10208))
        self.assertEqual(p["v"], F(9375, 10208))
        self.assertEqual(p["c"], F(293, 2552))

    def test_exact_formula_exploration_n4_through_n64(self):
        for n in range(4, 65):
            report = verify_candidate(n)
            self.assertTrue(report["all_constraints"])
            self.assertEqual(report["active_orbits"], (1, 2))
            self.assertGreater(report["threshold_gap"], 0)

    def test_frozen_falsifier_n4_through_n256(self):
        for n in range(4, 257):
            report = verify_candidate(n)
            self.assertTrue(report["all_constraints"])
            self.assertEqual(report["minimum_dual_residual"], 0)
            self.assertGreater(report["threshold_gap"], 0)

    def test_family_is_not_silently_extended_to_n3(self):
        with self.assertRaises(ValueError):
            candidate_parameters(3)

    def test_rational_and_float_diagnostics_agree_without_deciding_sign(self):
        exact = verify_candidate(17)
        floating = floating_diagnostics(17)
        self.assertAlmostEqual(floating["c"], float(exact["c"]), places=14)
        self.assertAlmostEqual(
            floating["threshold_gap"], float(exact["threshold_gap"]), places=14
        )


if __name__ == "__main__":
    unittest.main()
