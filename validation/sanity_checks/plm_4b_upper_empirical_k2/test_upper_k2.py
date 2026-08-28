from fractions import Fraction as F
import unittest

from upper_k2_checker import (
    joint_squared_norm,
    curvature_lower_bound,
    old_population_h_bound,
    corrected_population_h_bound,
    objective_norm_upper,
    final_o_source_terms,
    o_absorption_ratios,
    r_absorption_ratios,
    certified_z_window_nonempty,
)


class JointGeometryTests(unittest.TestCase):
    def test_feature_cancellation_leaves_treatment_variance(self):
        probs = [F(1, 2), F(1, 2)]
        pi = [F(1, 2), F(-1, 2)]
        u = [F(1), F(-1)]
        gamma = F(3, 2)
        f = [-gamma * p for p in pi]
        lhs = joint_squared_norm(probs, pi, u, gamma, f)
        self.assertEqual(lhs, gamma * gamma)

    def test_exact_curvature_bound_survives_cancellation(self):
        probs = [F(1, 2), F(1, 2)]
        pi = [F(1, 2), F(-1, 2)]
        u = [F(1), F(-1)]
        gamma = F(3, 2)
        f = [-gamma * p for p in pi]
        lhs = joint_squared_norm(probs, pi, u, gamma, f)
        rhs = curvature_lower_bound(probs, f, gamma, F(1), F(1, 2))
        self.assertGreaterEqual(lhs, rhs)


class OBranchCorrectionTests(unittest.TestCase):
    def test_old_population_h_bound_misses_wz_square(self):
        r, wz = F(0), F(1, 4)
        self.assertEqual(old_population_h_bound(r, wz), F(0))
        self.assertEqual(corrected_population_h_bound(r, wz), F(1, 16))
        self.assertGreater(corrected_population_h_bound(r, wz), old_population_h_bound(r, wz))

    def test_objective_comparison_exposes_d_over_r_amplification(self):
        d, r, wz, ell = F(3, 5), F(1, 5), F(1, 10), F(1, 100)
        bound = objective_norm_upper(d, r, wz, ell)
        self.assertEqual(bound, d + d * wz / r + ell)

    def test_final_source_map_has_required_terms_but_no_standalone_threat(self):
        terms = final_o_source_terms()
        self.assertIn("(a*d/r)*wz", terms)
        self.assertIn("(d/r)*wz^2", terms)
        self.assertNotIn("(d/r)*wz", terms)
        self.assertNotIn("(d/r)*wz^3", terms)
        self.assertNotIn("lambda^-1*wz^2", terms)


class ExactAbsorptionGridTests(unittest.TestCase):
    def test_o_terms_absorb_on_exact_safe_branch_grid(self):
        vals = [F(0), F(1, 16), F(1, 4), F(1, 2)]
        qs = [F(1), F(1, 2), F(1, 4), F(1, 8)]
        checked = 0
        for a in vals:
            for s in vals:
                x = a + s
                for b in vals:
                    for t in vals:
                        y = b + t
                        if x > y:
                            continue
                        for q in qs:
                            h = max(q, F(1, 8))
                            ratios = o_absorption_ratios(a, x, y, s, h, q, q ** 12)
                            self.assertLessEqual(max(ratios.values()), F(32), ratios)
                            checked += 1
        self.assertGreater(checked, 100)

    def test_r_terms_absorb_on_exact_safe_branch_grid(self):
        vals = [F(0), F(1, 16), F(1, 4), F(1, 2)]
        qs = [F(1), F(1, 2), F(1, 4), F(1, 8)]
        checked = 0
        for a in vals:
            for s in vals:
                x = a + s
                for b in vals:
                    for t in vals:
                        y = b + t
                        if y >= x:
                            continue
                        for q in qs:
                            h = max(q, F(1, 8))
                            ratios = r_absorption_ratios(b, x, y, t, h, q, q ** 12)
                            self.assertLessEqual(max(ratios.values()), F(40), ratios)
                            checked += 1
        self.assertGreater(checked, 100)

    def test_small_n_certified_window_boundary(self):
        for n in (1, 2, 15):
            self.assertFalse(certified_z_window_nonempty(n, F(1, 16)))
        self.assertTrue(certified_z_window_nonempty(16, F(1, 16)))

    def test_o_all_zero_and_safe_equality_cells(self):
        zero = o_absorption_ratios(F(0), F(0), F(0), F(0), F(1), F(1), F(1))
        self.assertLessEqual(max(zero.values()), F(8), zero)
        equality = o_absorption_ratios(
            F(1, 8), F(1, 4), F(1, 4), F(1, 8), F(1, 16), F(1, 16), F(1, 16) ** 12
        )
        self.assertLessEqual(max(equality.values()), F(32), equality)

    def test_large_d_over_r_cell_keeps_only_absorbable_products(self):
        q = F(1, 256)
        ratios = o_absorption_ratios(
            F(1, 4), F(1, 4), F(1, 2), F(0), q, q, q ** 12
        )
        self.assertGreater((F(1, 2) + q + q ** 12) / q, F(100))
        self.assertLessEqual(max(ratios.values()), F(32), ratios)

    def test_r_large_d_over_r_cell(self):
        q = F(1, 256)
        ratios = r_absorption_ratios(
            F(1, 8), F(1, 2), F(1, 4), F(1, 8), q, q, q ** 12
        )
        self.assertLessEqual(max(ratios.values()), F(40), ratios)


if __name__ == "__main__":
    unittest.main()
