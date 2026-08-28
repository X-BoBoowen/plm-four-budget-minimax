import sys
import unittest
from fractions import Fraction as F
from pathlib import Path


CODE_DIR = Path(__file__).resolve().parents[1] / "code"
sys.path.insert(0, str(CODE_DIR))

from exact_audit import (  # noqa: E402
    convex_dual_threshold,
    factor_cost_certificate,
    feasible_radius,
    generalized_rho,
    moments,
    onset_multiplicity,
    profiled_gain,
    rank_budget_allows,
    scalar_global_minimum,
    threshold_regime,
)


class ExactAuditTests(unittest.TestCase):
    def test_scalar_two_support_recovers_constants_and_three_lambda_regimes(self):
        # Catches a missing factor 2 in lambda_c or a wrong zero-KKT branch.
        out = moments(
            phis=[[-1], [1]],
            ys=[[-1], [1]],
            probs=[F(1, 2), F(1, 2)],
            scopes=[0, 1],
        )
        self.assertEqual(out["Sigma"], ((F(1),),))
        self.assertEqual(out["C"], ((F(1),),))
        self.assertEqual(out["V"], ((F(1),),))
        self.assertEqual(out["M"], ((F(1),),))
        self.assertEqual(convex_dual_threshold(out["C"], out["V"], 1), 2)
        self.assertEqual(threshold_regime(1, 2), "BELOW")
        self.assertEqual(threshold_regime(2, 2), "EQUAL")
        self.assertEqual(threshold_regime(3, 2), "ABOVE")

    def test_unequal_three_support_reproduces_t5_radius_and_boundary_split(self):
        # Catches probability normalization, radial-facet, or clamping errors.
        common = dict(ys=[[-2], [0], [2]], probs=[F(1, 8), F(3, 4), F(1, 8)], scopes=[0, 1, 2])
        out = moments(phis=[[-2], [0], [2]], **common)
        self.assertEqual(out["Sigma"], ((F(1),),))
        self.assertEqual(out["C"], ((F(1),),))
        self.assertEqual(out["V"], ((F(1),),))
        self.assertEqual(feasible_radius([[-2], [0], [2]], [1], [F(1, 2), F(-1, 2)]), F(1, 2))
        self.assertEqual(feasible_radius([[-1], [1]], [1], [F(1, 2), F(-1, 2)]), 1)
        self.assertEqual(scalar_global_minimum(mu=1, lam=F(8, 9), radius=1), (F(1, 2), False))
        self.assertEqual(scalar_global_minimum(mu=1, lam=F(8, 9), radius=F(1, 2)), (F(1, 4), True))

    def test_singular_scope_distinguishes_finite_and_infinite_quotients(self):
        # Catches an illegal inverse on ker(V) or failure to detect task-active blindness.
        V = ((F(1), F(0)), (F(0), F(0)))
        M_finite = ((F(1), F(0)), (F(0), F(0)))
        M_infinite = ((F(1), F(0)), (F(0), F(1)))
        self.assertEqual(generalized_rho(M_finite, V), (1, 1))
        self.assertEqual(generalized_rho(M_infinite, V), ("INFINITY", 1))
        self.assertEqual(convex_dual_threshold(M_finite, V, 1), 2)
        self.assertEqual(convex_dual_threshold(M_infinite, V, 1), "INFINITY")

    def test_repeated_three_dimensional_eigenvalue_and_e3_multiplicity(self):
        # Catches collapsing a repeated generalized eigenspace to one direction.
        phis = [[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]
        out = moments(phis=phis, ys=phis, probs=[F(1, 4)] * 4, scopes=[0, 1, 2, 3])
        I3 = ((F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1)))
        self.assertEqual(out["Sigma"], I3)
        self.assertEqual(out["V"], I3)
        self.assertEqual(out["C"], I3)
        self.assertEqual(generalized_rho(out["M"], out["V"]), (1, 3))
        self.assertEqual(onset_multiplicity(3, 3), 6)

    def test_support_four_unequal_probabilities_has_exact_centered_r3_d3_moments(self):
        # Catches float coercion and assumes neither equal weights nor diagonal moments.
        probs = [F(1, 10), F(2, 10), F(3, 10), F(4, 10)]
        phis = [[1, 0, 0], [0, 1, 0], [0, 0, 1], [F(-1, 4), F(-1, 2), F(-3, 4)]]
        out = moments(phis=phis, ys=phis, probs=probs, scopes=[0, 1, 2, 3])
        self.assertEqual(out["mean_phi"], (F(0), F(0), F(0)))
        self.assertEqual(out["mean_y"], (F(0), F(0), F(0)))
        self.assertEqual(out["Sigma"], ((F(1, 8), F(1, 20), F(3, 40)), (F(1, 20), F(3, 10), F(3, 20)), (F(3, 40), F(3, 20), F(21, 40))))
        self.assertEqual(out["V"], out["Sigma"])

    def test_resolvent_gain_is_bounded_with_zero_residual_at_k_zero(self):
        # Catches a wrong mu/2 placement or transpose in the profiled task gain.
        C = ((F(1), F(0)), (F(0), F(2)))
        Sigma = ((F(1), F(0)), (F(0), F(3)))
        K = ((F(1), F(-1), F(0)), (F(0), F(1), F(-1)))
        gain = profiled_gain(C, K, Sigma, 2)
        self.assertLessEqual(gain, 10)  # ||C K||_F^2 and 2/mu=1
        self.assertEqual(profiled_gain(C, ((F(0),) * 3,) * 2, Sigma, 2), 0)

    def test_factor_variational_cost_and_rank_budget(self):
        # Catches the proposed weight on the wrong side or sqrt(2 mu lambda) error.
        W = ((F(2), F(0)), (F(0), F(3)))
        V = ((F(4), F(0)), (F(0), F(9)))
        cert = factor_cost_certificate(W, V, mu=2, lam=16, expert_count=3)
        self.assertEqual(cert["weighted_nuclear"], 13)
        self.assertEqual(cert["induced_cost"], 104)
        self.assertEqual(cert["factor_cost"], 104)
        self.assertEqual(cert["residual"], 0)
        self.assertTrue(rank_budget_allows(W, 3))
        I3 = ((F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1)))
        self.assertFalse(rank_budget_allows(I3, 3))

    def test_d1_d2_d3_and_e2_e3_are_explicitly_covered(self):
        # Catches accidental loss of the required dimensional/expert audit envelope.
        for dim in (1, 2, 3):
            M = tuple(tuple(F(i == j) for j in range(dim)) for i in range(dim))
            V = M
            self.assertEqual(generalized_rho(M, V), (1, dim))
        self.assertEqual(onset_multiplicity(1, 2), 1)
        self.assertEqual(onset_multiplicity(1, 3), 2)


if __name__ == "__main__":
    unittest.main()
