import math
import unittest
from fractions import Fraction as F

import planarsel_k1_search as ps


class TestPlanarselK1Search(unittest.TestCase):
    def test_count_enumeration_is_complete(self):
        for n in (2, 3, 4, 5, 6):
            counts = ps.enumerate_counts(n)
            self.assertEqual(len(counts), math.comb(n + 2, 2))
            self.assertEqual(len(set(counts)), len(counts))
            self.assertTrue(all(min(k) >= 0 and sum(k) == n for k in counts))

    def test_known_k0_exact_certificate(self):
        p = (F(7, 9), F(1, 9), F(1, 9))
        alpha = {
            (3, 0, 0): F(3, 5),
            (2, 1, 0): F(1, 5),
            (2, 0, 1): F(1, 5),
        }
        cert = ps.verify_cd_certificate(p, 3, alpha, F(1, 5))
        self.assertTrue(cert["valid"])
        self.assertEqual(cert["weight_sum_residual"], F(0))
        self.assertEqual(cert["slack_matrix"], ((F(0), F(0)), (F(0), F(0))))

    def test_malformed_certificate_is_rejected(self):
        p = (F(1, 3), F(1, 3), F(1, 3))
        cert = ps.verify_cd_certificate(p, 3, {(3, 0, 0): F(2)}, F(1, 5))
        self.assertFalse(cert["valid"])
        self.assertNotEqual(cert["weight_sum_residual"], F(0))

    def test_non_psd_geometry_is_rejected(self):
        self.assertFalse(ps.is_psd2(((F(1), F(2)), (F(2), F(1)))))

    def test_exact_counterexample_schema_and_hand_value(self):
        p = (F(1, 3), F(1, 3), F(1, 3))
        G = ((F(1), F(0)), (F(0), F(1)))
        out = ps.exact_falsifier_residual(p, G, 2)
        required = {
            "n", "p", "G", "G_psd", "trace_GM", "all_values",
            "active_counts", "minimum", "target", "slack",
            "normalized_value", "evidence",
        }
        self.assertTrue(required.issubset(out))
        self.assertEqual(len(out["all_values"]), math.comb(4, 2))
        self.assertEqual(out["minimum"], F(1, 18))
        self.assertEqual(out["trace_GM"], F(4, 9))
        self.assertEqual(out["target"], F(4, 27))
        self.assertLess(out["slack"], 0)
        self.assertEqual(out["evidence"], "EXACT_RATIONAL")

    def test_rational_float_consistency(self):
        p = (F(2, 5), F(1, 5), F(2, 5))
        G = ((F(3, 2), F(-1, 4)), (F(-1, 4), F(1)))
        exact = ps.exact_falsifier_residual(p, G, 4)
        approx = ps.float_falsifier_residual(tuple(map(float, p)),
                                             tuple(tuple(map(float, r)) for r in G), 4)
        self.assertAlmostEqual(float(exact["minimum"]), approx["minimum"], places=12)
        self.assertAlmostEqual(float(exact["trace_GM"]), approx["trace_GM"], places=12)
        self.assertAlmostEqual(float(exact["slack"]), approx["slack"], places=12)

    def test_violated_cd_matrix_fails(self):
        p = (F(1, 3), F(1, 3), F(1, 3))
        cert = ps.verify_cd_certificate(p, 2, {(2, 0, 0): F(1)}, F(1, 3))
        self.assertFalse(cert["valid"])
        self.assertFalse(cert["slack_psd"])

    def test_heuristic_primal_recovers_k0_extremal_value(self):
        out = ps.heuristic_primal_minimax((7 / 9, 1 / 9, 1 / 9), 3)
        self.assertAlmostEqual(out["value"], 1 / 5, places=10)
        self.assertAlmostEqual(out["trace_GM"], 1.0, places=10)
        self.assertGreaterEqual(out["G_min_eigenvalue"], -1e-10)
        self.assertEqual(out["evidence"], "HEURISTIC_FLOAT")

    def test_all_n_corner_certificate_at_planar_lower_family(self):
        for n in (4, 5, 6):
            p = (F(3 * n - 2, 3 * n), F(1, 3 * n), F(1, 3 * n))
            alpha1 = F(n * n, 1) * p[1] / (2 * n - 1)
            alpha = {
                (n, 0, 0): 1 - 2 * alpha1,
                (n - 1, 1, 0): alpha1,
                (n - 1, 0, 1): alpha1,
            }
            cert = ps.verify_cd_certificate(p, n, alpha, F(1, 2 * n - 1))
            self.assertTrue(cert["valid"])
            self.assertEqual(cert["slack_matrix"], ((F(0), F(0)), (F(0), F(0))))

    def test_exact_equality_basis_extractor(self):
        p = (F(7, 9), F(1, 9), F(1, 9))
        alpha = ps.find_exact_equality_basis(p, 3, F(1, 5))
        self.assertIsNotNone(alpha)
        cert = ps.verify_cd_certificate(p, 3, alpha, F(1, 5))
        self.assertTrue(cert["valid"])
        self.assertEqual(cert["slack_matrix"], ((F(0), F(0)), (F(0), F(0))))

    def test_half_population_hypergeometric_certificate_outside_corner(self):
        p = (F(1, 3), F(1, 3), F(1, 3))
        alpha = ps.half_population_certificate(p, 6)
        cert = ps.verify_cd_certificate(p, 6, alpha, F(1, 11))
        self.assertTrue(cert["valid"])
        self.assertEqual(cert["slack_matrix"], ((F(0), F(0)), (F(0), F(0))))
        self.assertEqual(sum(alpha.values(), F(0)), F(1))


if __name__ == "__main__":
    unittest.main()
