import unittest
from fractions import Fraction as F

from planarsel_k2_certificates import (
    adversarial_mass_frame,
    enumerate_counts,
    exact_falsifier_residual,
    find_exact_equality_bases,
    half_population_certificate,
    n4_core_certificate,
    rational_geometry_frame,
    rare_face_certificate,
    verify_cd_certificate,
)


class TestPlanarselK2Certificates(unittest.TestCase):
    def test_count_enumeration_complete_for_full_extended_range(self):
        for n in range(4, 21):
            counts = enumerate_counts(n)
            self.assertEqual(len(counts), (n + 1) * (n + 2) // 2)
            self.assertEqual(len(set(counts)), len(counts))
            self.assertTrue(all(sum(k) == n and min(k) >= 0 for k in counts))

    def test_rare_face_exact_centered_moment_and_cd(self):
        # Ordered, outside the dominant corner, and strictly below rare threshold.
        n = 4
        p = (F(11, 20), F(13, 40), F(1, 8))
        cert = rare_face_certificate(p, n)
        self.assertTrue(cert["valid"])
        self.assertEqual(cert["mean_q1"], cert["mu"])
        self.assertEqual(cert["moment_matrix"][1][1], p[2] ** 2)
        self.assertEqual(cert["moment_matrix"][0][1], -F(1, 7) * p[1] * p[2])
        self.assertEqual(cert["slack_matrix"][0][1], 0)
        self.assertGreaterEqual(cert["scalar_margin"], 0)

    def test_rare_face_threshold_endpoint(self):
        n = 4
        p = (F(1, 2), F(3, 8), F(1, 8))
        cert = rare_face_certificate(p, n)
        self.assertTrue(cert["valid"])
        self.assertEqual(cert["slack_matrix"][1][1], 0)
        self.assertLessEqual(cert["a"] + 1, n)

    def test_rare_face_dominant_boundary_overlap(self):
        n = 4
        # p1+p2=T_4=7/16 and p2=1/8.
        p = (F(9, 16), F(5, 16), F(1, 8))
        cert = rare_face_certificate(p, n, allow_dominant_boundary=True)
        self.assertTrue(cert["valid"])
        self.assertGreaterEqual(cert["scalar_margin"], 0)

    def test_rare_face_rejects_mass_outside_frozen_hypotheses(self):
        with self.assertRaises(ValueError):
            rare_face_certificate((F(1, 2), F(1, 4), F(1, 4)), 4)

    def test_half_population_core_certificate(self):
        n = 4
        p = (F(1, 2), F(1, 4), F(1, 4))
        alpha = half_population_certificate(p, n)
        audit = verify_cd_certificate(p, n, alpha, F(1, 7))
        self.assertTrue(audit["valid"])
        self.assertEqual(audit["slack_matrix"], ((F(0), F(0)), (F(0), F(0))))

    def test_malformed_cd_certificate_is_rejected(self):
        n = 4
        p = (F(1, 2), F(1, 4), F(1, 4))
        audit = verify_cd_certificate(p, n, {(4, 0, 0): F(1, 2)}, F(1, 7))
        self.assertFalse(audit["valid"])
        self.assertNotEqual(audit["weight_sum_residual"], 0)

    def test_exact_counterexample_schema_checks_every_count(self):
        n = 4
        p = (F(1, 2), F(1, 4), F(1, 4))
        g = ((F(1), F(0)), (F(0), F(1)))
        result = exact_falsifier_residual(p, g, n)
        self.assertEqual(len(result["all_values"]), 15)
        self.assertTrue(result["G_psd"])
        self.assertFalse(result["is_counterexample"])

    def test_exact_n4_basis_extractor_returns_verified_certificates(self):
        masses = [
            (F(3, 4), F(1, 8), F(1, 8)),
            (F(1, 2), F(3, 8), F(1, 8)),
            (F(1, 3), F(1, 3), F(1, 3)),
            (F(9, 20), F(3, 10), F(1, 4)),
        ]
        for p in masses:
            bases = find_exact_equality_bases(p, 4, limit=3)
            self.assertTrue(bases)
            for alpha in bases:
                self.assertTrue(verify_cd_certificate(p, 4, alpha, F(1, 7))["valid"])

    def test_n4_core_formula_on_complete_rational_mesh(self):
        denominator = 96
        checked = 0
        for i in range(denominator + 1):
            for j in range(denominator + 1 - i):
                p1, p2 = F(i, denominator), F(j, denominator)
                p0 = 1 - p1 - p2
                if p0 >= p1 >= p2 >= F(1, 8):
                    alpha = n4_core_certificate((p0, p1, p2))
                    audit = verify_cd_certificate((p0, p1, p2), 4, alpha, F(1, 7))
                    self.assertTrue(audit["valid"])
                    self.assertEqual(audit["slack_matrix"],
                                     ((F(0), F(0)), (F(0), F(0))))
                    checked += 1
        self.assertEqual(checked, 331)

    def test_extended_falsifier_frames_cover_every_budget(self):
        geometries = rational_geometry_frame()
        self.assertGreaterEqual(len(geometries), 100)
        for g in geometries:
            self.assertGreaterEqual(g[0][0], 0)
            self.assertGreaterEqual(g[1][1], 0)
            self.assertGreaterEqual(g[0][0] * g[1][1] - g[0][1] ** 2, 0)
        for n in range(4, 21):
            masses = adversarial_mass_frame(n)
            self.assertGreaterEqual(len(masses), 12)
            self.assertIn((F(1, 3), F(1, 3), F(1, 3)), masses)
            self.assertTrue(any(p[2] == F(1, 2 * n) for p in masses))


if __name__ == "__main__":
    unittest.main()
