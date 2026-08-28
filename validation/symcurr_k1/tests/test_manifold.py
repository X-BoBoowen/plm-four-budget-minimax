from fractions import Fraction as F
import importlib.util
from pathlib import Path
import unittest


CODE = Path(__file__).parents[1] / "code" / "geometry.py"


def load(testcase):
    testcase.assertTrue(CODE.exists(), "geometry.py missing in RED phase")
    spec = importlib.util.spec_from_file_location("symcurr_k1_geometry", CODE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class FunctionalCollapseManifoldTests(unittest.TestCase):
    def test_one_step_preserves_unequal_positive_ratios_exactly(self):
        g = load(self)
        c = (F(1, 5), F(7, 5))
        q = (F(2), F(1), F(1))
        state = g.proportional_state(c, q)
        terminal, audit = g.sample_step(state, ((F(1),), F(3)), F(1, 8))
        expected_q = (F(3, 4), F(-1, 4), F(-1, 4))
        self.assertEqual(terminal, g.proportional_state(c, expected_q))
        self.assertEqual(audit["residual"], F(5))
        self.assertEqual(g.proportional_coordinates(terminal), (c, expected_q))

    def test_dataset_contributions_are_positive_proportional(self):
        g = load(self)
        c = (F(1, 5), F(7, 5))
        state = g.proportional_state(c, (F(2), F(1), F(1)))
        data = (((F(-1),), F(0)), ((F(0),), F(0)), ((F(1),), F(0)))
        vectors = g.contribution_vectors(state, data)
        self.assertEqual(vectors[1], tuple(F(49) * value for value in vectors[0]))
        self.assertTrue(g.functionally_collapsed(state, data))

    def test_gauge_rescaling_leaves_parameter_state_unchanged(self):
        g = load(self)
        c = (F(1), F(7))
        q = (F(2, 5), F(1, 5), F(1, 5))
        c2, q2 = g.gauge_rescale(c, q, F(5))
        self.assertEqual(c2, (F(1, 5), F(7, 5)))
        self.assertEqual(q2, (F(2), F(1), F(1)))
        self.assertEqual(g.proportional_state(c, q), g.proportional_state(c2, q2))
        self.assertEqual(sum(value * value for value in c2), F(2))

    def test_dimension_and_codimension_remove_one_gauge_degree(self):
        g = load(self)
        self.assertEqual(g.collapse_dimensions(input_dimension=1, width=2),
                         {"ambient": 6, "dimension": 4, "codimension": 2})
        self.assertEqual(g.collapse_dimensions(input_dimension=2, width=3),
                         {"ambient": 12, "dimension": 6, "codimension": 6})

    def test_standard_unit_splitting_is_tangent(self):
        g = load(self)
        q = (F(2), F(-1), F(3))
        direction = g.ratio_tangent(q, (F(1), F(-1)))
        self.assertEqual(direction, (q, tuple(-value for value in q)))
        self.assertTrue(g.is_normalized_ratio_tangent((F(1), F(1)),
                                                       (F(1), F(-1))))

    def test_invariant_unit_line_induces_exact_quotient_with_coupling_retained(self):
        g = load(self)
        matrix = ((F(1), F(2), F(3)),
                  (F(0), F(1, 2), F(0)),
                  (F(0), F(0), F(1, 3)))
        result = g.induced_quotient(matrix, (F(1), F(0), F(0)))
        self.assertEqual(result["unit_residual"], (F(0), F(0), F(0)))
        self.assertEqual(result["quotient"], ((F(1, 2), F(0)),
                                               (F(0), F(1, 3))))
        self.assertEqual(result["normal_to_tangent_coupling"], (F(2), F(3)))

    def test_jordan_chain_at_unit_survives_in_quotient(self):
        g = load(self)
        matrix = ((F(1), F(1), F(0)),
                  (F(0), F(1), F(0)),
                  (F(0), F(0), F(1, 2)))
        audit = g.unit_jordan_audit(matrix, (F(1), F(0), F(0)))
        self.assertEqual(audit["algebraic_multiplicity"], 2)
        self.assertEqual(audit["geometric_multiplicity"], 1)
        self.assertFalse(audit["semisimple"])
        self.assertTrue(audit["quotient_retains_unit"])


if __name__ == "__main__":
    unittest.main()
