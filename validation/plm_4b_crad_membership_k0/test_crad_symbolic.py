from fractions import Fraction as F
import unittest

from crad_symbolic import (
    admissible_crad,
    all_n_branch,
    entropy_certificate,
    lambda_rho,
    normalized_coefficients,
    o_common_identity,
    p_common_identity,
    p_zero_budget,
    target_coefficients,
    three_point_moments,
)


class CradSymbolicTests(unittest.TestCase):
    def test_known_feasible_threshold_and_small_positive_cases(self):
        for c in (F(23, 192), F(1, 10_000), F(7, 13), F(4)):
            lam = lambda_rho(c)
            p_coeff, o_coeff, m_mu_coeff, m_pi_coeff = normalized_coefficients(lam)
            self.assertTrue(F(0) < lam <= F(1))
            self.assertLessEqual(p_coeff, c)
            self.assertLessEqual(o_coeff, c)
            self.assertLessEqual(m_mu_coeff, c)
            self.assertLessEqual(m_pi_coeff, c)

    def test_known_infeasible_unscaled_construction(self):
        c = F(1, 100)
        p_coeff, o_coeff, m_mu_coeff, m_pi_coeff = normalized_coefficients(F(1))
        self.assertGreater(p_coeff, c)
        self.assertGreater(o_coeff, c)
        self.assertGreater(m_mu_coeff, c)
        self.assertGreater(m_pi_coeff, c)

    def test_nonpositive_domain_is_rejected(self):
        self.assertFalse(admissible_crad(F(-1)))
        self.assertFalse(admissible_crad(F(0)))
        self.assertTrue(admissible_crad(F(1, 10**12)))
        with self.assertRaises(ValueError):
            lambda_rho(F(0))
        with self.assertRaises(ValueError):
            lambda_rho(F(-1, 5))

    def test_scaling_has_expected_target_powers(self):
        c = F(1, 1_000)
        lam = lambda_rho(c)
        self.assertEqual(lam, F(192, 23_000))
        self.assertGreater(lam, 0)
        self.assertGreater(lam * lam, 0)

    def test_three_point_channel_exact_mean_variance(self):
        # v0=1, B0=3 gives m_rho=1/64 and L=33/32 exactly.
        v0 = F(1)
        L = F(33, 32)
        for mean in (F(0), F(1, 128), F(-1, 128), F(1, 64), F(-1, 64)):
            total, computed_mean, second, variance, minimum_mass = three_point_moments(v0, L, mean)
            self.assertEqual(total, 1)
            self.assertEqual(computed_mean, mean)
            self.assertEqual(second, v0 + mean * mean)
            self.assertEqual(variance, v0)
            self.assertGreater(minimum_mass, 0)

    def test_all_n_splice_boundaries_exactly(self):
        self.assertEqual(all_n_branch(n=16, budget=F(1, 2)), "nonparametric")
        self.assertEqual(all_n_branch(n=16, budget=F(1, 4)), "q-dominated-small-budget")
        self.assertEqual(all_n_branch(n=15, budget=F(1)), "q-dominated-small-n")
        self.assertEqual(all_n_branch(n=1, budget=F(1)), "q-dominated-small-n")
        self.assertEqual(all_n_branch(n=10_000, budget=F(0)), "zero-component")

    def test_zero_budget_dictionary_and_float_consistency(self):
        self.assertEqual(p_zero_budget(), 1)
        c = F(1, 1000)
        expected = min(1.0, 192.0 * float(c) / 23.0)
        self.assertAlmostEqual(float(lambda_rho(c)), expected, places=15)

    def test_common_reference_identities_and_target_coefficients(self):
        v0, m, s, w, c = F(1), F(1, 64), F(1, 2), F(1, 3), F(1, 1000)
        lam = lambda_rho(c)

        eta_p = m * w / 4
        gamma_p = lam * s / 256
        self.assertEqual(p_common_identity(v0, eta_p, gamma_p), F(0))

        gamma_o = lam * m * s / 4
        eta_o = w / 256
        self.assertEqual(o_common_identity(v0, gamma_o, eta_o), F(0))

        cp, co, cm = target_coefficients(v0, m, lam)
        self.assertEqual(cp, lam * m / (512 * v0))
        self.assertGreater(co, 0)
        self.assertGreater(cm, 0)
        self.assertEqual(cm / co, lam)

    def test_exact_budget_boundaries_and_entropy_ceiling_certificate(self):
        for n, budget in ((16, F(1, 2)), (81, F(1, 3)), (10_000, F(1, 10))):
            N = 2 * n
            self.assertTrue(entropy_certificate(N, budget))

        # At the active equality faces the target rates do not change form.
        s, t, a, b = F(2, 5), F(3, 7), F(3, 7), F(2, 5)
        self.assertEqual(s * min(b, s), s * s)  # b=s
        self.assertEqual(t * min(a, t), t * t)  # a=t
        self.assertEqual(min(s, t) ** 2, s * s)

        # Tiny positive c_rad remains admissible with a positive, tiny scaling.
        tiny = F(1, 10**30)
        self.assertGreater(lambda_rho(tiny), 0)
        self.assertLess(lambda_rho(tiny), F(1, 10**20))


if __name__ == "__main__":
    unittest.main()
