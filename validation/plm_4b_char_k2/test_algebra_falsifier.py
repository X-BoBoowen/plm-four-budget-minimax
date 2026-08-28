import unittest
from fractions import Fraction as F

from algebra_falsifier import envelope_terms, scan_rational_grid


class AlgebraEnvelopeTests(unittest.TestCase):
    def test_zero_face_catches_spurious_positive_term(self):
        got = envelope_terms(F(0), F(0), F(0), F(0))
        self.assertEqual(got["x_star"], F(0))
        self.assertEqual(got["v_upper"], F(0))

    def test_p1_face_catches_missing_capacity_cross_term(self):
        got = envelope_terms(F(1, 4), F(0), F(0), F(1, 4))
        self.assertEqual(got["x_star"], F(5, 64))
        self.assertEqual(got["v_upper"], F(1, 16))

    def test_mirror_face_catches_orientation_swap_error(self):
        got = envelope_terms(F(0), F(1, 4), F(1, 4), F(0))
        self.assertEqual(got["x_star"], F(5, 64))
        self.assertEqual(got["v_upper"], F(1, 16))

    def test_g14_face_catches_untruncated_at_term(self):
        got = envelope_terms(F(1, 4), F(0), F(0), F(1, 16))
        self.assertEqual(got["x_star"], F(5, 1024))
        self.assertEqual(got["v_upper"], F(1, 256))

    def test_rational_grid_reports_only_exact_ratios(self):
        report = scan_rational_grid(denominator=8)
        self.assertGreater(report["positive_points"], 0)
        self.assertIsInstance(report["min_v_over_x"], F)
        self.assertIsInstance(report["max_v_over_x"], F)
        self.assertGreater(report["min_v_over_x"], 0)
        self.assertGreaterEqual(report["max_v_over_x"], report["min_v_over_x"])


if __name__ == "__main__":
    unittest.main()

