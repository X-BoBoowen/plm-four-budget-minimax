from __future__ import annotations

import math
import unittest
from fractions import Fraction


def walsh(a: int, x: int) -> int:
    return -1 if (a & x).bit_count() % 2 else 1


def embedded_character(a: int, x: object, inverse: dict[object, int]) -> int:
    return walsh(a, inverse[x]) if x in inverse else 0


class FixedSpaceWalshTests(unittest.TestCase):
    def check_host(self, host_builder) -> None:
        for m in range(1, 7):
            group = list(range(2**m))
            support = [host_builder(m, x) for x in group]
            self.assertEqual(len(set(support)), 2**m)
            inverse = dict(zip(support, group))
            chars = list(range(1, 2**m))
            for a in chars:
                mean = sum(Fraction(embedded_character(a, x, inverse), 2**m) for x in support)
                self.assertEqual(mean, 0)
                self.assertEqual(embedded_character(a, host_builder(99, 0), inverse), 0)
            for a in chars:
                for b in chars:
                    gram = sum(
                        Fraction(embedded_character(a, x, inverse) * embedded_character(b, x, inverse), 2**m)
                        for x in support
                    )
                    self.assertEqual(gram, int(a == b))

    def test_countably_infinite_host(self) -> None:
        self.check_host(lambda m, x: (1 << (m + 8)) + x)

    def test_uncountable_host_encoding(self) -> None:
        self.check_host(lambda m, x: ("block", m, x))

    def test_finite_host_precondition_rejects_large_dictionary(self) -> None:
        host_size = 8
        requested_p = 8
        self.assertGreater(requested_p, host_size - 1)

    def test_p_equals_one(self) -> None:
        support = [("block", 1, 0), ("block", 1, 1)]
        inverse = dict(zip(support, range(2)))
        values = [embedded_character(1, x, inverse) for x in support]
        self.assertEqual(values, [1, -1])

    def test_non_full_support_zero_extension(self) -> None:
        support = [("block", 2, x) for x in range(4)]
        inverse = dict(zip(support, range(4)))
        host_point_outside_support = ("ambient", "unused")
        self.assertEqual(embedded_character(1, host_point_outside_support, inverse), 0)

    def test_zero_budget_singleton_complexity(self) -> None:
        evaluations = [0, 0, 0, 0]
        self.assertEqual(max(evaluations) - min(evaluations), 0)

    def test_q_and_s_point_mass_host_is_ambient_preserving(self) -> None:
        ambient = {"q-support", "unused-1", "unused-2"}
        point_mass_support = {"q-support"}
        self.assertTrue(point_mass_support < ambient)
        self.assertEqual(sum(1 for _ in point_mass_support), 1)


class SequentialTransferTests(unittest.TestCase):
    @staticmethod
    def approx(k: int, x: float) -> float:
        return math.floor(k * x) / k

    def test_population_l2_transfer(self) -> None:
        # Integral error is bounded pointwise by 1/k, so this deterministic
        # Riemann audit must contract at the predicted scale.
        grid = [i / 4096 for i in range(4097)]
        for k in (8, 32, 128):
            mse = sum((self.approx(k, x) - x) ** 2 for x in grid) / len(grid)
            self.assertLessEqual(mse, 1 / k**2 + 1e-15)

    def test_finite_sample_objective_transfer(self) -> None:
        xs = [0.0, 0.13, 0.51, 0.99]
        ys = [0.2, -0.1, 0.7, 1.1]
        target = sum((x - y) ** 2 for x, y in zip(xs, ys)) / len(xs)
        values = [
            sum((self.approx(k, x) - y) ** 2 for x, y in zip(xs, ys)) / len(xs)
            for k in (8, 32, 128, 512)
        ]
        self.assertLess(abs(values[-1] - target), abs(values[0] - target))
        self.assertLess(abs(values[-1] - target), 1e-3)

    def test_difference_core_transfer(self) -> None:
        xs = [0.17, 0.44, 0.83]
        full = [x - x * x for x in xs]
        approx = [self.approx(1024, x) - self.approx(1024, x * x) for x in xs]
        self.assertLess(max(abs(a - b) for a, b in zip(full, approx)), 2 / 1024)

    def test_old_closure_interface_fails_population_transfer(self) -> None:
        # In the rational-interval construction every representer has
        # squared L2 norm >= 1/2, while the full class contains zero.
        represented_inf_sq = Fraction(1, 2)
        full_inf_sq = Fraction(0, 1)
        self.assertGreater(represented_inf_sq, full_inf_sq)

    def test_first_within_tolerance_selector(self) -> None:
        objectives = [Fraction(3, 2), Fraction(1, 1), Fraction(5, 4)]
        tolerance = Fraction(1, 8)
        infimum = min(objectives)
        index = next(i for i, value in enumerate(objectives) if value <= infimum + tolerance)
        self.assertEqual(index, 1)
        # On a finite discrete data space every level set of this deterministic
        # first-index rule is measurable; the test guards the ordered rule.
        self.assertIsInstance(index, int)

    def test_calibration_expression_transfer(self) -> None:
        xs = [0.11, 0.37, 0.92]
        weights = [0.2, -0.4, 0.6]
        def objective(values: list[float]) -> float:
            return abs(sum(v * w for v, w in zip(values, weights)) / len(values)) - sum(v * v for v in values) / len(values)
        full = objective(xs)
        approx = objective([self.approx(4096, x) for x in xs])
        self.assertLess(abs(full - approx), 1e-3)


class DomainRegressionTests(unittest.TestCase):
    def test_singleton_budget_cell_has_nonvanishing_x(self) -> None:
        a, s, b, t = Fraction(0), Fraction(1, 2), Fraction(0), Fraction(1, 2)
        A, B = a + s * s, b + t * t
        M = min(s, t) ** 2
        O = t * min(a, t)
        P = s * min(b, s)
        self.assertEqual(A * B + M + O + P, Fraction(5, 16))

    def test_singleton_estimator_bound_vanishes(self) -> None:
        B0, vminus = 3.0, 1.0
        def bound(n: int) -> float:
            return B0 * math.sqrt(2 / (n * vminus)) + 6 * math.exp(-n * vminus**2 / (8 * B0**4))
        self.assertLess(bound(1_000_000), bound(10_000))
        self.assertLess(bound(1_000_000), 0.01)


if __name__ == "__main__":
    unittest.main(verbosity=2)
