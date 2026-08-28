from fractions import Fraction as F
import importlib.util
from pathlib import Path
import unittest


CODE = Path(__file__).parents[1] / "code" / "probe.py"


def load_probe(testcase):
    testcase.assertTrue(CODE.exists(), "F3 implementation is intentionally missing in RED phase")
    spec = importlib.util.spec_from_file_location("f3_probe", CODE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class F3ProbeTests(unittest.TestCase):
    def test_identical_neurons_remain_identical(self):
        p = load_probe(self)
        s = p.state([F(1), F(1)], [(F(1),), (F(1),)], [F(0), F(0)])
        out, _ = p.step(s, (F(1),), F(0), F(1, 2))
        self.assertEqual(out["a"][0], out["a"][1])
        self.assertEqual(out["w"][0], out["w"][1])
        self.assertEqual(out["b"][0], out["b"][1])

    def test_active_transverse_matrix_is_exact_formula(self):
        p = load_probe(self)
        s = p.state([F(1), F(1)], [(F(1),), (F(1),)], [F(0), F(0)])
        matrix = p.transverse_matrix(s, (F(1),), F(0), F(1, 2))
        self.assertEqual(matrix, ((F(1), F(-1), F(-1)),
                                  (F(-1), F(1), F(0)),
                                  (F(-1), F(0), F(1))))

    def test_width_three_repeats_standard_block(self):
        p = load_probe(self)
        s = p.state([F(1)] * 3, [(F(1),)] * 3, [F(0)] * 3)
        blocks = p.transverse_blocks(s, (F(1),), F(0), F(1, 4))
        self.assertEqual(len(blocks), 2)
        self.assertEqual(blocks[0], blocks[1])

    def test_permutation_equivariance(self):
        p = load_probe(self)
        s = p.state([F(1), F(2)], [(F(1),), (F(-1),)], [F(0), F(1, 3)])
        left = p.permute(p.step(s, (F(1),), F(1), F(1, 5))[0], [1, 0])
        right = p.step(p.permute(s, [1, 0]), (F(1),), F(1), F(1, 5))[0]
        self.assertEqual(left, right)

    def test_coverage_and_residual_report(self):
        p = load_probe(self)
        cov = p.coverage_matrix()
        self.assertEqual(cov["d"], {1, 2})
        self.assertEqual(cov["m"], {1, 2, 3})
        self.assertEqual(cov["n"], {2, 3, 4})
        self.assertTrue(all(cov[k] for k in cov if k not in {"d", "m", "n"}))
        report = p.audit_case()
        self.assertEqual(report["diagonal_residual"], F(0))
        self.assertEqual(report["rational_float_gap"], 0.0)

    def test_exact_characteristic_polynomial_and_sturm_count(self):
        p = load_probe(self)
        matrix = ((F(2), F(0), F(0)),
                  (F(0), F(1, 2), F(0)),
                  (F(0), F(0), F(-1, 2)))
        polynomial = p.characteristic_polynomial_3x3(matrix)
        self.assertEqual(polynomial, (F(1), F(-2), F(-1, 4), F(1, 2)))
        self.assertEqual(p.sturm_root_count(polynomial, F(-1), F(1)), 2)


if __name__ == "__main__":
    unittest.main()
