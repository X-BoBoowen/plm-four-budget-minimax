from fractions import Fraction as F
import importlib.util
from pathlib import Path
import unittest


CODE = Path(__file__).parents[1] / "code" / "exact_dynamics.py"
CERT = Path(__file__).parents[1] / "code" / "certificates.py"


def load(path, name, testcase):
    testcase.assertTrue(path.exists(), f"{name} implementation missing in RED phase")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class BlockAndCertificateTests(unittest.TestCase):
    def test_tangent_and_transverse_blocks_are_distinct_exact_formulas(self):
        p = load(CODE, "symcurr_exact_blocks", self)
        tangent, transverse = p.sample_blocks(F(1), (F(1),), F(1),
                                               ((F(1),), F(0)), F(1, 4), 2)
        self.assertEqual(tangent,
                         ((F(-1), F(-2), F(-2)),
                          (F(-2), F(1, 2), F(-1, 2)),
                          (F(-2), F(-1, 2), F(1, 2))))
        self.assertEqual(transverse,
                         ((F(1), F(-1), F(-1)),
                          (F(-1), F(1), F(0)),
                          (F(-1), F(0), F(1))))

    def test_inactive_visit_has_identity_blocks(self):
        p = load(CODE, "symcurr_exact_inactive", self)
        tangent, transverse = p.sample_blocks(F(1), (F(0),), F(-1),
                                               ((F(1),), F(3)), F(1, 4), 3)
        self.assertEqual(tangent, p.identity(3))
        self.assertEqual(transverse, p.identity(3))

    def test_width_three_repeats_two_transverse_blocks(self):
        p = load(CODE, "symcurr_exact_width", self)
        state = p.symmetric_state(F(1), (F(1),), F(1), 3)
        data = [((F(1),), F(0)), ((F(-1),), F(0)), ((F(0),), F(1))]
        result = p.epoch_blocks(state, data, (0, 1, 2), F(1, 8))
        self.assertEqual(result["transverse_multiplicity"], 2)

    def test_zero_risk_scaling_direction_is_neutral(self):
        p = load(CODE, "symcurr_exact_scaling", self)
        tangent, _ = p.sample_blocks(F(1, 2), (F(0),), F(1),
                                      ((F(0),), F(1)), F(1, 4), 2)
        direction = (F(-1, 2), F(0), F(1))
        self.assertEqual(p.matvec(tangent, direction), direction)

    def test_schur_test_distinguishes_full_and_transverse_stability(self):
        c = load(CERT, "symcurr_cert", self)
        stable = ((F(1, 2), F(0), F(0)),
                  (F(0), F(1, 3), F(0)),
                  (F(0), F(0), F(-1, 4)))
        unstable = ((F(2), F(0), F(0)),
                    (F(0), F(1, 3), F(0)),
                    (F(0), F(0), F(1, 4)))
        self.assertTrue(c.schur_stable_matrix(stable))
        self.assertFalse(c.schur_stable_matrix(unstable))
        self.assertEqual(c.full_stability(stable, unstable),
                         {"tangent": True, "transverse": False, "full": False})

    def test_cycle_and_gate_certificate_reports_independent_residuals(self):
        p = load(CODE, "symcurr_exact_cycle", self)
        state = p.symmetric_state(F(1, 2), (F(0),), F(1), 2)
        data = [((F(-1),), F(1)), ((F(0),), F(1)), ((F(1),), F(1))]
        report = p.cycle_certificate(state, data, (0, 1, 2), F(1, 4))
        self.assertEqual(report["cycle_residual"], (F(0),) * 6)
        self.assertEqual(report["minimum_gate_margin"], F(1))
        self.assertEqual(report["risk"], F(0))

    def test_transverse_block_transports_base_parameter_exactly(self):
        p = load(CODE, "symcurr_exact_transport", self)
        state = p.symmetric_state(F(2, 3), (F(1, 2),), F(3, 4), 2)
        data = [((F(-1),), F(2)), ((F(0),), F(-1)), ((F(1),), F(1))]
        result = p.epoch_blocks(state, data, (0, 2, 1), F(1, 8))
        base = (state["a"][0],) + state["w"][0] + (state["b"][0],)
        terminal = ((result["terminal"]["a"][0],)
                    + result["terminal"]["w"][0]
                    + (result["terminal"]["b"][0],))
        self.assertEqual(p.matvec(result["transverse"], base), terminal)


if __name__ == "__main__":
    unittest.main()
