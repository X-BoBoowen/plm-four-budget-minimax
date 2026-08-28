from fractions import Fraction as F
from pathlib import Path
import sys
import unittest


CODE = Path(__file__).resolve().parents[1] / "code"
sys.path.insert(0, str(CODE))

from exact_certificates import (  # noqa: E402
    audit_scalar_instance,
    conditional_variance,
    gate_feasible_scalar,
    generalized_rho_diagonal,
    global_square,
    hard_soft_scope_gap,
    moments_scalar,
    reduced_scalar,
    scope_square,
)


class ExactCertificateTests(unittest.TestCase):
 def test_b1_unequal_weights_vector_gate_nonuniform_target(self):
    weights = [F(1, 6), F(1, 3), F(1, 2)]
    gates = [(F(1), F(0)), (F(1, 2), F(1, 2)), (F(0), F(1))]
    scopes = [0, 0, 1]
    target = (F(1, 3), F(2, 3))

    local = scope_square(weights, gates, scopes, target)
    global_ = global_square(weights, gates, target)
    variance = conditional_variance(weights, gates, scopes)
    self.assertEqual(local - global_, variance)


 def test_b1_scope_refinement_increment(self):
    weights = [F(1, 6), F(1, 3), F(1, 2)]
    gates = [(F(1), F(0)), (F(1, 2), F(1, 2)), (F(0), F(1))]
    coarse = [0, 0, 1]
    fine = [0, 1, 2]
    target = (F(1, 2), F(1, 2))
    self.assertGreaterEqual(
        scope_square(weights, gates, fine, target),
        scope_square(weights, gates, coarse, target),
    )


 def test_f_b_top1_consistent_cross_covariance_is_negative(self):
    weights = [F(1, 8)] * 8
    scopes = [0] * 4 + [1] * 4
    p1 = [F(51, 100)] * 3 + [F(1, 100)]
    p1 += [F(99, 100)] + [F(49, 100)] * 3
    probs = [(p, 1 - p) for p in p1]
    dispatch = [(F(1), F(0)) if p > F(1, 2) else (F(0), F(1)) for p in p1]
    self.assertEqual(hard_soft_scope_gap(weights, dispatch, probs, scopes), F(-23, 400))


 def test_scalar_kernel_exact_reduction_and_threshold(self):
    self.assertEqual(reduced_scalar(mu=F(1), lam=F(8, 9), t2=F(1, 2)), F(8, 9))
    cert = audit_scalar_instance(mu=F(1), lam=F(8, 9), t2_bound=F(1))
    self.assertEqual(cert["critical_lambda"], F(2))
    self.assertEqual(cert["unconstrained_t2"], F(1, 2))
    self.assertEqual(cert["minimizer_t2"], F(1, 2))
    self.assertTrue(all(value == 0 for key, value in cert.items() if key.endswith("_residual")))


 def test_same_moments_different_feasible_global_minimizers(self):
    support_a = [F(-1), F(1)]
    weights_a = [F(1, 2), F(1, 2)]
    support_b = [F(-2), F(0), F(2)]
    weights_b = [F(1, 8), F(3, 4), F(1, 8)]
    self.assertEqual(moments_scalar(weights_a, support_a, support_a), (F(0), F(0), F(1), F(1)))
    self.assertEqual(moments_scalar(weights_b, support_b, support_b), (F(0), F(0), F(1), F(1)))

    cert_a = audit_scalar_instance(mu=F(1), lam=F(8, 9), t2_bound=F(1))
    cert_b = audit_scalar_instance(mu=F(1), lam=F(8, 9), t2_bound=F(1, 4))
    self.assertEqual(cert_a["minimizer_t2"], F(1, 2))
    self.assertEqual(cert_b["minimizer_t2"], F(1, 4))
    self.assertEqual(cert_a["location"], "interior")
    self.assertEqual(cert_b["location"], "boundary")


 def test_known_infeasible_gate_and_fraction_float_consistency(self):
    self.assertTrue(gate_feasible_scalar([F(-2), F(0), F(2)], F(1, 2)))
    self.assertFalse(gate_feasible_scalar([F(-2), F(0), F(2)], F(3, 4)))
    exact = reduced_scalar(F(1), F(8, 9), F(1, 4))
    floating = 1.0 / 1.25 + (4.0 / 9.0) * 0.25
    self.assertLess(abs(float(exact) - floating), 1e-15)

 def test_singular_generalized_curvature_and_refinement(self):
    self.assertEqual(
        generalized_rho_diagonal([F(1), F(0)], [F(1), F(0)]), F(1)
    )
    self.assertEqual(
        generalized_rho_diagonal([F(1), F(0)], [F(2), F(1)]), F(1, 2)
    )
    self.assertEqual(
        generalized_rho_diagonal([F(0), F(1)], [F(1), F(0)]), float("inf")
    )


if __name__ == "__main__":
    unittest.main()
