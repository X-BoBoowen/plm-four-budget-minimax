import importlib.util
from pathlib import Path
import unittest


CODE = Path(__file__).parents[1] / "code" / "search.py"


def load_module(testcase):
    spec = importlib.util.spec_from_file_location("symcurr_search_engine", CODE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class SearchEngineTests(unittest.TestCase):
    def test_frozen_label_and_seed_counts(self):
        p = load_module(self)
        self.assertEqual(len(p.frozen_label_triples()), 120)
        self.assertEqual(len(p.frozen_symmetric_seeds()), 343)

    def test_newton_recovers_known_strict_zero_risk_fixed_point(self):
        p = load_module(self)
        data = [((-1.0,), 1.0), ((0.0,), 1.0), ((1.0,), 1.0)]
        result = p.newton_symmetric_cycle(data, (0, 1, 2), 0.25,
                                          seed=(0.5, 0.0, 1.0), epochs=1)
        self.assertTrue(result["converged"])
        self.assertLess(result["cycle_residual"], 1e-12)
        self.assertGreater(result["gate_margin"], 0.9)
        self.assertLess(result["risk"], 1e-12)

    def test_candidate_record_separates_full_and_transverse_spectra(self):
        p = load_module(self)
        data = [((-1.0,), 1.0), ((0.0,), 1.0), ((1.0,), 1.0)]
        result = p.newton_symmetric_cycle(data, (0, 1, 2), 0.25,
                                          seed=(0.5, 0.0, 1.0), epochs=1)
        self.assertIn("tangent_radius", result)
        self.assertIn("transverse_radius", result)
        self.assertIn("full_stable", result)
        self.assertFalse(result["full_stable"])


if __name__ == "__main__":
    unittest.main()

