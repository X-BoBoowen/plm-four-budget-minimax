import unittest
import json
from fractions import Fraction as F
from pathlib import Path

from planarsel_search import exact_r3, enumerate_counts, float_r3


class ExactEnumeratorTests(unittest.TestCase):
    def test_two_point_witness(self):
        result = exact_r3([[F(0)], [F(1)]], [F(5, 6), F(1, 6)], [[F(1)]])
        self.assertEqual(result["points"], [[F(0)], [F(1)]])
        self.assertEqual(result["masses"], [F(5, 6), F(1, 6)])
        self.assertEqual(result["gram"], [[F(1)]])
        self.assertEqual(result["numerator"], F(1, 36))
        self.assertEqual(result["variance"], F(5, 36))
        self.assertEqual(result["ratio"], F(1, 5))
        self.assertEqual(result["count_vector_cardinality"], 4)

    def test_equilateral_three_point_witness(self):
        points = [[F(0), F(0)], [F(1), F(0)], [F(0), F(1)]]
        gram = [[F(1), F(1, 2)], [F(1, 2), F(1)]]
        result = exact_r3(points, [F(7, 9), F(1, 9), F(1, 9)], gram)
        self.assertEqual(result["numerator"], F(1, 27))
        self.assertEqual(result["variance"], F(5, 27))
        self.assertEqual(result["ratio"], F(1, 5))

    def test_four_point_witness(self):
        points = [[F(0), F(0)], [F(1), F(0)], [F(0), F(1)], [F(1), F(1)]]
        gram = [[F(1), F(1, 2)], [F(1, 2), F(1)]]
        result = exact_r3(points, [F(22, 27), F(2, 27), F(2, 27), F(1, 27)], gram)
        self.assertEqual(result["numerator"], F(1, 27))
        self.assertEqual(result["variance"], F(2, 9))
        self.assertEqual(result["ratio"], F(1, 6))

    def test_equal_mass_triangle_has_zero(self):
        points = [[F(0), F(0)], [F(1), F(0)], [F(0), F(1)]]
        gram = [[F(1), F(1, 2)], [F(1, 2), F(1)]]
        result = exact_r3(points, [F(1, 3)] * 3, gram)
        self.assertEqual(result["numerator"], F(0))
        self.assertIn((1, 1, 1), result["minimizing_counts"])

    def test_invalid_inputs_fail(self):
        with self.assertRaises(ValueError):
            exact_r3([[F(0)], [F(1)]], [F(1), F(0)], [[F(1)]])
        with self.assertRaises(ValueError):
            exact_r3([[F(0)], [F(1)]], [F(2), F(-1)], [[F(1)]])
        with self.assertRaises(ValueError):
            exact_r3([[F(0)], [F(1)]], [F(1, 3), F(1, 3)], [[F(1)]])
        with self.assertRaises(ValueError):
            exact_r3([[F(0)], [F(0)]], [F(1, 2), F(1, 2)], [[F(1)]])
        with self.assertRaises(ValueError):
            exact_r3([[F(0), F(0)], [F(1)]], [F(1, 2), F(1, 2)], [[F(1)]])

    def test_rational_float_consistency_and_residuals(self):
        points = [[F(0), F(0)], [F(1), F(0)], [F(0), F(1)]]
        masses = [F(7, 9), F(1, 9), F(1, 9)]
        gram = [[F(1), F(1, 2)], [F(1, 2), F(1)]]
        exact = exact_r3(points, masses, gram)
        approx = float_r3(points, masses, gram)
        self.assertLess(abs(float(exact["ratio"]) - approx["ratio"]), 1e-12)
        self.assertEqual(exact["residuals"]["mass_sum"], F(0))
        self.assertTrue(exact["residuals"]["strictly_positive_masses"])
        self.assertGreater(exact["residuals"]["variance"], 0)
        self.assertTrue(all(sum(c) == 3 for c in exact["minimizing_counts"]))
        self.assertEqual(len(enumerate_counts(6, 3)), 56)

    def test_saved_heuristic_output_preserves_candidate_certificates(self):
        output_path = Path(__file__).with_name("heuristic_output.json")
        payload = json.loads(output_path.read_text(encoding="utf-8"))
        self.assertEqual(set(payload["results"]), {"2", "3", "4", "5", "6"})
        required = {
            "arithmetic", "support_size", "sample_index", "masses", "points",
            "mean", "variance", "numerator", "ratio", "minimizing_counts",
            "count_vector_cardinality", "residuals",
        }
        for candidate in payload["results"].values():
            self.assertTrue(required.issubset(candidate))
            self.assertAlmostEqual(sum(candidate["masses"]), 1.0, places=12)
            self.assertTrue(all(sum(count) == 3 for count in candidate["minimizing_counts"]))


if __name__ == "__main__":
    unittest.main()
