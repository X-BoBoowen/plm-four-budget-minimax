from fractions import Fraction as F
import importlib.util
from pathlib import Path
import unittest


CODE = Path(__file__).parents[1] / "code" / "probe.py"


def load_probe(testcase):
    testcase.assertTrue(CODE.exists(), "F2 implementation is intentionally missing in RED phase")
    spec = importlib.util.spec_from_file_location("f2_probe", CODE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class F2ProbeTests(unittest.TestCase):
    def test_strict_dead_box_has_positive_volume_certificate(self):
        p = load_probe(self)
        cert = p.gate_box_certificate([(F(-2), F(-1))], (F(-2), F(-1)), (F(1),))
        self.assertEqual(cert["classification"], "strictly_dead")
        self.assertGreater(cert["volume"], 0)

    def test_other_example_can_revive_a_dead_gate(self):
        p = load_probe(self)
        s = p.state([F(1)], [(F(1),)], [F(-1, 2)])
        dataset = [((F(1),), F(2)), ((F(0),), F(0))]
        before = p.activation_matrix(s, dataset)
        after, _ = p.step(s, dataset[0][0], dataset[0][1], F(1))
        later = p.activation_matrix(after, dataset)
        self.assertEqual(before[0][1], 0)
        self.assertEqual(later[0][1], 1)

    def test_access_signature_is_prefix_defined(self):
        p = load_probe(self)
        s = p.state([F(1)], [(F(1),)], [F(-1, 2)])
        dataset = [((F(1),), F(2)), ((F(0),), F(0))]
        sig = p.prefix_access_signature(s, dataset, [0, 1], F(1))
        self.assertIn((1, 0, 1), sig["active"])
        self.assertEqual(sig["states_observed"], 3)

    def test_fraction_float_and_residual_fields_exist(self):
        p = load_probe(self)
        report = p.audit_case()
        self.assertEqual(report["rational_float_gap"], 0.0)
        for key in ("gate_residual", "risk_residual", "dimension", "width",
                    "sample_count", "epochs"):
            self.assertIn(key, report)

    def test_coverage_matrix_contains_all_required_axes(self):
        p = load_probe(self)
        cov = p.coverage_matrix()
        self.assertEqual(cov["d"], {1, 2})
        self.assertEqual(cov["m"], {1, 2, 3})
        self.assertEqual(cov["n"], {2, 3, 4})
        self.assertTrue(all(cov[k] for k in cov if k not in {"d", "m", "n"}))


if __name__ == "__main__":
    unittest.main()

