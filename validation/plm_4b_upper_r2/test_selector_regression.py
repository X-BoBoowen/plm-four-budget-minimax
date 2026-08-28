from fractions import Fraction
import unittest

from selector_regression import (
    branch,
    budgets,
    fallback_certificate,
    r1_fixture,
    scores,
)


class SelectorRegressionTests(unittest.TestCase):
    def test_redundancy_on_exact_rational_grid(self):
        grid = [Fraction(i, 8) for i in range(9)]
        for a in grid:
            for s in grid:
                for b in grid:
                    for t in grid:
                        vals = scores(a, s, b, t)
                        self.assertLessEqual(vals["V"], vals["W"])
                        self.assertLessEqual(vals["W"], 4 * vals["V"])

    def test_public_total_budget_branch(self):
        fixtures = [
            ("all_zero", 0, 0, 0, 0, "O"),
            ("p1_face", Fraction(1, 8), 0, 0, Fraction(1, 8), "O"),
            ("mirror_face", 0, Fraction(1, 8), Fraction(1, 8), 0, "O"),
            ("g14_a_gt_t", Fraction(3, 4), 0, 0, Fraction(1, 8), "R"),
            ("b_gt_s", 0, Fraction(1, 8), Fraction(3, 4), 0, "O"),
            ("tie", Fraction(1, 8), Fraction(1, 8), Fraction(1, 4), 0, "O"),
        ]
        for name, a, s, b, t, expected in fixtures:
            with self.subTest(name=name):
                self.assertEqual(branch(a, s, b, t), expected)

    def test_r1_counterexample_routes_to_o_without_d(self):
        fixture = r1_fixture(10**16)
        self.assertEqual(fixture["branch"], "O")
        self.assertEqual(fixture["action"], "O")
        self.assertGreater(fixture["lambda"], 0)
        self.assertLessEqual(fixture["target"], 3 * fixture["r"])

    def test_fallback_has_registered_positive_certificate(self):
        fixtures = [
            (0, Fraction(1, 2), Fraction(1, 2), 0, 10**16, "P"),
            (Fraction(3, 4), 0, 0, Fraction(1, 2), 10**16, "O"),
            (0, 0, 0, 0, 1, "q"),
        ]
        for a, s, b, t, n, expected_term in fixtures:
            with self.subTest(term=expected_term):
                cert = fallback_certificate(a, s, b, t, n)
                self.assertTrue(cert["fallback"])
                self.assertEqual(cert["term"], expected_term)
                self.assertGreater(cert["lower_bound"], 0)

    def test_safe_branch_tuning_has_no_zero_over_zero(self):
        result = budgets(0, 0, 0, 0, 10**16)
        self.assertEqual(result["action"], "O")
        self.assertGreater(result["d"], 0)
        self.assertGreater(result["lambda"], 0)

    def test_selected_target_is_factor_two_of_w(self):
        grid = [Fraction(i, 8) for i in range(9)]
        for a in grid:
            for s in grid:
                for b in grid:
                    for t in grid:
                        vals = scores(a, s, b, t)
                        self.assertLessEqual(vals["selected"], 2 * vals["W"])


if __name__ == "__main__":
    unittest.main()
