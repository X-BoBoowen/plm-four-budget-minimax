import unittest

import numpy as np

from validation.als_hadamard_k1.src.hadamard_k1 import (
    build_construction,
    finite_difference_sweep_action,
    jacobian_spectrum_certificate,
    linearized_sweep_action,
    sequential_sweep,
)


class JacobianTests(unittest.TestCase):
    def setUp(self):
        construction = build_construction(b=4, L=4, numeric="float")
        self.P = construction["P"]
        self.Q = construction["Q"]
        self.R = construction["R"]

    def test_analytic_action_matches_central_finite_difference(self):
        rng = np.random.default_rng(20260810)
        directions = []
        for _ in range(3):
            direction = tuple(rng.normal(size=self.P.shape) for _ in range(3))
            scale = np.sqrt(sum(np.linalg.norm(part) ** 2 for part in direction))
            directions.append(tuple(part / scale for part in direction))

        for direction in directions:
            analytic = linearized_sweep_action(self.P, self.Q, self.R, *direction)
            finite = finite_difference_sweep_action(
                self.P, self.Q, self.R, *direction, step=2e-6
            )
            for exact_part, finite_part in zip(analytic, finite):
                self.assertLess(np.linalg.norm(exact_part - finite_part), 2e-7)

    def test_complete_spectrum_counts_and_semisimplicity(self):
        certificate = jacobian_spectrum_certificate(b=4, L=4)
        self.assertEqual(certificate["parameter_dimension"], 1536)
        self.assertEqual(certificate["tangent_dimension"], 256)
        self.assertEqual(certificate["normal_dimension"], 1280)
        self.assertEqual(certificate["eigenvalue_one_algebraic"], 256)
        self.assertEqual(certificate["eigenvalue_one_geometric"], 256)
        self.assertEqual(certificate["eigenvalue_zero_algebraic"], 1280)
        self.assertEqual(certificate["eigenvalue_zero_geometric"], 1280)
        self.assertTrue(certificate["idempotent"])

    def test_linearized_sweep_is_idempotent_on_arbitrary_directions(self):
        rng = np.random.default_rng(7)
        direction = tuple(rng.normal(size=self.P.shape) for _ in range(3))
        once = linearized_sweep_action(self.P, self.Q, self.R, *direction)
        twice = linearized_sweep_action(self.P, self.Q, self.R, *once)
        for once_part, twice_part in zip(once, twice):
            self.assertLess(np.linalg.norm(once_part - twice_part), 2e-11)

    def test_missing_and_cross_block_single_mode_directions_are_killed(self):
        zero = np.zeros_like(self.P)

        missing_q = zero.copy()
        missing_q[8, 0] = 1.0
        result = linearized_sweep_action(self.P, self.Q, self.R, zero, missing_q, zero)
        self.assertLess(np.sqrt(sum(np.linalg.norm(part) ** 2 for part in result)), 1e-12)

        cross_block_p = zero.copy()
        cross_block_p[4, 0] = 1.0
        result = linearized_sweep_action(self.P, self.Q, self.R, cross_block_p, zero, zero)
        self.assertLess(np.sqrt(sum(np.linalg.norm(part) ** 2 for part in result)), 1e-12)

    def test_scaling_gauge_direction_is_fixed_by_jacobian(self):
        dP = self.P.copy()
        dQ = -self.Q.copy()
        dR = np.zeros_like(self.R)
        result = linearized_sweep_action(self.P, self.Q, self.R, dP, dQ, dR)
        for expected, observed in zip((dP, dQ, dR), result):
            self.assertLess(np.linalg.norm(expected - observed), 2e-11)


if __name__ == "__main__":
    unittest.main()
