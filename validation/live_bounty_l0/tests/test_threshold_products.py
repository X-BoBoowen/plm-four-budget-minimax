from pathlib import Path
import importlib.util
import unittest


CODE = Path(__file__).parents[1] / "code" / "threshold_products.py"


def load_module(testcase):
    testcase.assertTrue(CODE.exists(), "threshold_products.py missing in RED phase")
    spec = importlib.util.spec_from_file_location("lb2_threshold_products", CODE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ThresholdProductTests(unittest.TestCase):
    def test_exact_cardinality(self):
        m = load_module(self)
        for k in range(1, 4):
            for n in range(1, 5):
                concepts = m.product_threshold_class(k, n)
                self.assertEqual(len(concepts), (n + 1) ** k)
                self.assertEqual(len(set(concepts)), len(concepts))

    def test_exact_vc_dimension_small_cases(self):
        m = load_module(self)
        for k in range(1, 4):
            for n in range(1, 4):
                concepts = m.product_threshold_class(k, n)
                self.assertEqual(m.vc_dimension(concepts, k * n), k)

    def test_two_points_in_one_block_are_not_shattered(self):
        m = load_module(self)
        concepts = m.product_threshold_class(2, 3)
        # Block-major positions: positions 0 and 1 are ordered points in block 0.
        traces = {tuple(c[i] for i in (0, 1)) for c in concepts}
        self.assertNotIn((1, 0), traces)
        self.assertEqual(traces, {(0, 0), (0, 1), (1, 1)})

    def test_one_point_per_block_is_shattered(self):
        m = load_module(self)
        k, n = 3, 2
        concepts = m.product_threshold_class(k, n)
        positions = (0, n, 2 * n)
        traces = {tuple(c[i] for i in positions) for c in concepts}
        self.assertEqual(len(traces), 2 ** k)


if __name__ == "__main__":
    unittest.main()
