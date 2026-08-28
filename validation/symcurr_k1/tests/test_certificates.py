from fractions import Fraction as F
import importlib.util
from pathlib import Path
import unittest


CODE = Path(__file__).parents[1] / "code" / "certificates.py"


def load(testcase):
    testcase.assertTrue(CODE.exists(), "certificates.py missing in RED phase")
    spec = importlib.util.spec_from_file_location("symcurr_k1_certificates", CODE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class CertificateContractTests(unittest.TestCase):
    def test_interval_cycle_residual_requires_every_component_to_contain_zero(self):
        c = load(self)
        good = ((F(-1, 100), F(1, 100)), (F(0), F(0)))
        bad = ((F(1, 100), F(2, 100)), (F(-1), F(1)))
        self.assertEqual(c.interval_cycle_residual(good),
                         {"contains_zero": True, "max_width": F(1, 50)})
        self.assertFalse(c.interval_cycle_residual(bad)["contains_zero"])

    def test_exact_jury_certificate_for_quadratic(self):
        c = load(self)
        self.assertTrue(c.quadratic_schur_certificate((F(1), F(-5, 6), F(1, 6)))["stable"])
        self.assertFalse(c.quadratic_schur_certificate((F(1), F(-5, 2), F(1)))["stable"])

    def test_open_box_volume_and_uniform_probability_are_exact(self):
        c = load(self)
        bounds = ((F(-1), F(1)), (F(0), F(1)), (F(1), F(4)))
        cert = c.open_box_certificate(bounds, F(-4), F(4))
        self.assertEqual(cert["volume"], F(6))
        self.assertEqual(cert["uniform_probability"], F(3, 256))
        self.assertTrue(cert["open"])

    def test_degenerate_box_is_not_an_open_tube(self):
        c = load(self)
        cert = c.open_box_certificate(((F(0), F(0)), (F(-1), F(1))),
                                      F(-4), F(4))
        self.assertFalse(cert["open"])
        self.assertEqual(cert["volume"], F(0))


if __name__ == "__main__":
    unittest.main()
