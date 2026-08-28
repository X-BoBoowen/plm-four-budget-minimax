from fractions import Fraction as F
import importlib.util
from pathlib import Path
import unittest


CODE = Path(__file__).parents[1] / "code" / "native_control.py"


def load(testcase):
    testcase.assertTrue(CODE.exists(), "native_control.py missing in RED phase")
    spec = importlib.util.spec_from_file_location("symcurr_k1_native_control", CODE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class NativeControlTests(unittest.TestCase):
    def test_strict_native_itinerary_matches_forced_control_until_gate_divergence(self):
        n = load(self)
        state = {"a": (F(1), F(1)), "w": ((F(1),), (F(1),)), "b": (F(0), F(0))}
        sample = ((F(1),), F(0))
        result = n.matched_step_comparison(state, sample, F(1, 8), (1, 1))
        self.assertEqual(result["parameter_residual"], (F(0),) * 6)
        self.assertEqual(result["risk_residual"], F(0))

    def test_native_gate_split_and_specialization_are_permutation_invariant(self):
        n = load(self)
        state = {"a": (F(1), F(1)), "w": ((F(1),), (F(-1),)), "b": (F(0), F(0))}
        data = (((F(-1),), F(0)), ((F(1),), F(0)))
        audit = n.gate_and_specialization_audit(state, data)
        swapped = {"a": tuple(reversed(state["a"])),
                   "w": tuple(reversed(state["w"])),
                   "b": tuple(reversed(state["b"]))}
        self.assertTrue(audit["neuron_specific_gate_split"])
        self.assertTrue(audit["functionally_specialized"])
        self.assertEqual(audit, n.gate_and_specialization_audit(swapped, data))


if __name__ == "__main__":
    unittest.main()
