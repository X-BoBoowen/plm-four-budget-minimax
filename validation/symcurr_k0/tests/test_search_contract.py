import importlib.util
from pathlib import Path
import unittest


CODE = Path(__file__).parents[1] / "code" / "search.py"


def load_module(testcase):
    testcase.assertTrue(CODE.exists(), "search implementation missing in RED phase")
    spec = importlib.util.spec_from_file_location("symcurr_search", CODE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class SearchContractTests(unittest.TestCase):
    def test_n2_is_obstruction_only(self):
        p = load_module(self)
        self.assertEqual(p.legal_search_stage(2, algebraic_n3_obstruction=False),
                         "obstruction_only")

    def test_n3_is_first_positive_search(self):
        p = load_module(self)
        self.assertEqual(p.legal_search_stage(3, algebraic_n3_obstruction=False),
                         "primary")

    def test_n4_requires_algebraic_n3_obstruction(self):
        p = load_module(self)
        self.assertEqual(p.legal_search_stage(4, algebraic_n3_obstruction=False),
                         "forbidden")
        self.assertEqual(p.legal_search_stage(4, algebraic_n3_obstruction=True),
                         "escalation")

    def test_search_nonhit_has_zero_evidence(self):
        p = load_module(self)
        self.assertEqual(p.classify_search_result([]), "SEARCH NON-HIT — ZERO EVIDENCE")


if __name__ == "__main__":
    unittest.main()

