from fractions import Fraction as F
import importlib.util
from pathlib import Path
import unittest


CODE = Path(__file__).parents[1] / "code" / "interval_certification.py"


def load(testcase):
    testcase.assertTrue(CODE.exists(), "interval_certification.py missing in RED phase")
    spec = importlib.util.spec_from_file_location("symcurr_k1_intervals", CODE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class IntervalCertificationTests(unittest.TestCase):
    def test_interval_multiplication_handles_mixed_signs(self):
        c = load(self)
        self.assertEqual(c.Interval(F(-2), F(3)) * c.Interval(F(-5), F(-1)),
                         c.Interval(F(-15), F(10)))

    def test_linear_krawczyk_box_is_strictly_interior(self):
        c = load(self)
        center = (F(0), F(0))
        residual = (F(0), F(0))
        jacobian = ((c.Interval.point(F(2)), c.Interval.point(F(0))),
                    (c.Interval.point(F(0)), c.Interval.point(F(3))))
        inverse = ((F(1, 2), F(0)), (F(0), F(1, 3)))
        result = c.krawczyk_box(center, residual, jacobian, inverse,
                                (F(1, 10), F(1, 10)))
        self.assertTrue(result["strict_inclusion"])
        self.assertTrue(result["unique_root"])

    def test_fixed_itinerary_interval_step_encloses_exact_center(self):
        c = load(self)
        box = tuple(c.Interval(F(value) - F(1, 100), F(value) + F(1, 100))
                    for value in (F(2), F(1), F(1)))
        terminal, gate = c.symmetric_interval_step(
            box, ((F(1),), F(3)), F(1, 8), width=2, forced_gate=1)
        exact = (F(3, 4), F(-1, 4), F(-1, 4))
        self.assertTrue(all(interval.contains(value)
                            for interval, value in zip(terminal, exact)))
        self.assertGreater(gate.lower, 0)

    def test_interval_schur_recursion_certifies_exact_diagonal_cubic(self):
        c = load(self)
        polynomial = tuple(c.Interval.point(value)
                           for value in (F(1), F(-13, 12), F(3, 8), F(-1, 24)))
        cert = c.interval_schur_certificate(polynomial)
        self.assertTrue(cert["stable"])

    def test_transverse_interval_factor_matches_exact_active_formula(self):
        c = load(self)
        box = tuple(c.Interval.point(value) for value in (F(1), F(1), F(1)))
        matrix, gate = c.symmetric_interval_transverse(
            box, ((F(1),), F(0)), F(1, 4), width=2, forced_gate=1)
        expected = ((F(1), F(-1), F(-1)),
                    (F(-1), F(1), F(0)),
                    (F(-1), F(0), F(1)))
        self.assertEqual(matrix, tuple(tuple(c.Interval.point(value) for value in row)
                                       for row in expected))
        self.assertEqual(gate, c.Interval.point(F(2)))

    def test_unit_cubic_factor_produces_quotient_polynomial_without_deleting_jordan_data(self):
        c = load(self)
        cubic = tuple(c.Interval.point(value)
                      for value in (F(1), F(-11, 6), F(1), F(-1, 6)))
        quotient, remainder = c.quotient_polynomial_from_unit_cubic(cubic)
        self.assertEqual(quotient, tuple(c.Interval.point(value)
                                         for value in (F(1), F(-5, 6), F(1, 6))))
        self.assertEqual(remainder, c.Interval.point(F(0)))
        self.assertTrue(c.interval_schur_certificate(quotient)["stable"])

    def test_frozen_acb_candidate_replays_full_interval_certificate(self):
        c = load(self)
        center = (F(1548658995036119, 2500000000000000),
                  F(6208107631533589, 10000000000000000),
                  F(6832382778030779, 10000000000000000))
        radius = F(1, 100000)
        data = (((F(-1),), F(-1)), ((F(0),), F(2)), ((F(1),), F(1)))
        word, eta, itinerary = (0, 2, 1), F(1, 4), (1, 1, 1, 0, 1, 1)
        cert = c.certify_cycle_krawczyk(center, radius, data, word, eta, 2,
                                        itinerary)
        self.assertTrue(cert["strict_inclusion"])
        self.assertTrue(cert["unique_root"])
        self.assertTrue(cert["strict_gates"])
        tangent_polynomial = c.interval_characteristic_3x3(cert["tangent_box"])
        self.assertTrue(c.interval_schur_certificate(tangent_polynomial)["stable"])
        box = tuple(c.Interval(value - radius, value + radius) for value in center)
        transverse, _ = c.interval_cycle_transverse(box, data, word, eta, 2,
                                                     itinerary)
        quotient, _ = c.quotient_polynomial_from_unit_cubic(
            c.interval_characteristic_3x3(transverse))
        self.assertTrue(c.interval_schur_certificate(quotient)["stable"])
        self.assertGreater((quotient[0] + quotient[1] + quotient[2]).lower, 0)
        self.assertGreater(c.interval_risk(box, data).lower, 0)


if __name__ == "__main__":
    unittest.main()
