from fractions import Fraction as F
import importlib.util
from pathlib import Path
import unittest


CODE_PATH = Path(__file__).parents[1] / "code" / "gate_recurrence.py"


class GateRecurrenceTests(unittest.TestCase):
    def load_module(self):
        self.assertTrue(CODE_PATH.exists(), "production recurrence module is not implemented yet")
        spec = importlib.util.spec_from_file_location("gate_recurrence", CODE_PATH)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    def test_crossing_instance_has_exact_loss_ratio_and_gap(self):
        result = self.load_module().analyze(F(1), F(1), F(1, 3), 2, 2)
        self.assertEqual(result["status"], "crossing")
        self.assertEqual(result["k_star"], 2)
        self.assertEqual(result["w_a"], F(-1, 9))
        self.assertEqual(result["loss_ratio"], F(16, 81))
        self.assertGreater(result["risk_gap"], 0)
        self.assertTrue(all(v == 0 for v in result["residuals"].values()))

    def test_no_crossing_makes_schedules_identical(self):
        result = self.load_module().analyze(F(1), F(1), F(1, 10), 1, 2)
        self.assertEqual(result["status"], "no_crossing")
        self.assertEqual(result["w_ab"], result["w_ba"])
        self.assertEqual(result["risk_gap"], 0)
        self.assertTrue(all(v == 0 for v in result["residuals"].values()))

    def test_frozen_claimed_positive_tuple_is_exact_boundary(self):
        result = self.load_module().analyze(F(1), F(1), F(1, 2), 2, 2)
        self.assertEqual(result["status"], "boundary")
        self.assertEqual(result["boundary_step"], 1)

    def test_certificate_prints_exact_residuals(self):
        mod = self.load_module()
        result = mod.analyze(F(1), F(1), F(1, 3), 2, 2)
        certificate = mod.format_certificate(result)
        self.assertIn("recurrence_residual=0", certificate)
        self.assertIn("loss_ratio_residual=0", certificate)
        self.assertIn("risk_gap_residual=0", certificate)


if __name__ == "__main__":
    unittest.main()
