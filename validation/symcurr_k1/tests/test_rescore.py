from fractions import Fraction as F
import importlib.util
from pathlib import Path
import unittest


CODE = Path(__file__).parents[1] / "code" / "rescore.py"


def load(testcase):
    testcase.assertTrue(CODE.exists(), "rescore.py missing in RED phase")
    spec = importlib.util.spec_from_file_location("symcurr_k1_rescore", CODE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class RescoreContractTests(unittest.TestCase):
    def test_frozen_grammar_has_no_new_candidates(self):
        r = load(self)
        grammar = r.frozen_grammar()
        self.assertEqual(len(grammar["labels"]), 120)
        self.assertEqual(grammar["etas"], (F(1, 8), F(1, 4), F(1, 2), F(1)))
        self.assertEqual(grammar["orders"], ((0, 1, 2), (0, 2, 1)))
        self.assertEqual(grammar["epochs"], (1, 2))

    def test_candidate_record_separates_unit_and_quotient_evidence(self):
        r = load(self)
        matrix = ((F(1), F(1), F(0)),
                  (F(0), F(1, 2), F(0)),
                  (F(0), F(0), F(1, 3)))
        record = r.exact_rescore_record(matrix, (F(1), F(0), F(0)),
                                        cycle_residual=(F(0),) * 3,
                                        gate_margin=F(1, 4), risk=F(1, 8),
                                        curriculum=(0, 1, 2), epochs=1)
        self.assertEqual(record["unit_residual"], (F(0), F(0), F(0)))
        self.assertTrue(record["quotient_stable"])
        self.assertTrue(record["strict_positive_risk"])
        self.assertEqual(record["evidence"], "EXACT PROOF")

    def test_search_nonhit_remains_zero_evidence(self):
        r = load(self)
        self.assertEqual(r.search_evidence([]), "SEARCH NON-HIT — ZERO EVIDENCE")
        self.assertEqual(r.search_evidence([{"point": (0.0, 0.0, 0.0)}]), "HEURISTIC")

    def test_heuristic_quotient_rescore_retains_unit_residual_and_normal_radius(self):
        r = load(self)
        matrix = ((1.0, 2.0, 3.0),
                  (0.0, 0.5, 0.0),
                  (0.0, 0.0, 0.25))
        audit = r.heuristic_quotient_metrics(matrix, (1.0, 0.0, 0.0))
        self.assertLess(audit["unit_residual"], 1e-14)
        self.assertAlmostEqual(audit["quotient_radius"], 0.5)
        self.assertTrue(audit["quotient_stable"])
        self.assertEqual(audit["evidence"], "HEURISTIC")

    def test_actual_k0_rescore_uses_only_27_central_seeds(self):
        r = load(self)
        seeds = r.k0_executed_central_seeds()
        self.assertEqual(len(seeds), 27)
        self.assertEqual(set(value for seed in seeds for value in seed), {-1.0, 0.0, 1.0})


if __name__ == "__main__":
    unittest.main()
