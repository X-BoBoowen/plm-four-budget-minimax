from fractions import Fraction as F
import importlib.util
import inspect
from pathlib import Path
import unittest


CODE = Path(__file__).parents[1] / "code" / "probe.py"


def load_probe(testcase):
    testcase.assertTrue(CODE.exists(), "F1 implementation is intentionally missing in RED phase")
    spec = importlib.util.spec_from_file_location("f1_probe", CODE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class F1ProbeTests(unittest.TestCase):
    def test_active_update_is_exact(self):
        p = load_probe(self)
        s = p.state([F(1)], [(F(1),)], [F(0)])
        out = p.step(s, (F(1),), F(0), F(1, 2))[0]
        self.assertEqual(out, p.state([F(1, 2)], [(F(1, 2),)], [F(-1, 2)]))

    def test_inactive_update_is_identity(self):
        p = load_probe(self)
        s = p.state([F(1)], [(F(-1),)], [F(0)])
        out, audit = p.step(s, (F(1),), F(1), F(1, 2))
        self.assertEqual(out, s)
        self.assertEqual(audit["gates"], (0,))

    def test_swap_decomposition_has_zero_residual(self):
        p = load_probe(self)
        s = p.state([F(1)], [(F(1),)], [F(0)])
        samples = [((F(1),), F(0)), ((F(-1),), F(1))]
        cert = p.swap_decomposition(s, samples[0], samples[1], F(1, 2), (1,), (0,))
        self.assertTrue(all(v == 0 for v in cert["identity_residual"]))

    def test_fixed_cell_accepts_sample_specific_gate_columns(self):
        p = load_probe(self)
        parameters = inspect.signature(p.swap_decomposition).parameters
        self.assertIn("fixed_gates_i", parameters)
        self.assertIn("fixed_gates_j", parameters)

    def test_fraction_and_float_predictions_agree(self):
        p = load_probe(self)
        s = p.state([F(2, 3)], [(F(3, 5),)], [F(-1, 7)])
        exact = p.predict(s, (F(4, 9),))
        self.assertAlmostEqual(float(exact), p.predict_float(s, (4 / 9,)), places=14)

    def test_coverage_matrix_contains_all_required_axes(self):
        p = load_probe(self)
        cov = p.coverage_matrix()
        self.assertEqual(cov["d"], {1, 2})
        self.assertEqual(cov["m"], {1, 2, 3})
        self.assertEqual(cov["n"], {2, 3, 4})
        for key in ("one_pass", "two_epochs", "identical", "nonidentical",
                    "zero_bias", "nonzero_bias", "exact_gate", "lr_boundary",
                    "separable", "nonseparable", "permutations"):
            self.assertTrue(cov[key], key)


if __name__ == "__main__":
    unittest.main()
