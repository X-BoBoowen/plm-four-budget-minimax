import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from als_core import (  # noqa: E402
    als_sweep,
    compute_metrics,
    generate_random_model,
    init_factors,
    mode_update,
    relative_loss,
    run_trajectory,
)


class ALSCoreTests(unittest.TestCase):
    def test_rank_one_reaches_exact_fit_in_one_sweep(self):
        a = np.array([[1.0], [0.0]])
        b = np.array([[0.0], [1.0]])
        c = np.array([[1.0], [1.0]]) / np.sqrt(2.0)
        x, y, z = init_factors(2, 1, 7)
        x, y, z, _ = als_sweep(a, b, c, x, y, z)
        self.assertLess(relative_loss(a, b, c, x, y, z), 1e-10)

    def test_singular_gram_is_not_pseudoinverse_repaired(self):
        eye = np.eye(2)
        y = np.ones((2, 2))
        z = np.ones((2, 2))
        with self.assertRaises(np.linalg.LinAlgError):
            mode_update((eye, eye, eye), (np.zeros_like(y), y, z), 0)

    def test_factorized_update_matches_explicit_unfolding(self):
        a, b, c = generate_random_model(2, 5, 11)
        _, y, z = init_factors(5, 3, 13)
        x_fast, gram = mode_update((a, b, c), (np.zeros((5, 3)), y, z), 0)
        tensor = np.einsum("ir,jr,kr->ijk", a, b, c)
        design = np.column_stack(
            [np.kron(y[:, i], z[:, i]) for i in range(y.shape[1])]
        )
        unfolding = tensor.reshape(5, 25)
        x_direct = unfolding @ design @ np.linalg.inv(design.T @ design)
        self.assertTrue(np.allclose(gram, design.T @ design, atol=1e-10, rtol=1e-10))
        self.assertTrue(np.allclose(x_fast, x_direct, atol=1e-9, rtol=1e-9))

    def test_analytic_loss_matches_explicit_reconstruction(self):
        a, b, c = generate_random_model(2, 4, 17)
        x, y, z = init_factors(4, 3, 19)
        tensor = np.einsum("ir,jr,kr->ijk", a, b, c)
        model = np.einsum("ik,jk,lk->ijl", x, y, z)
        direct = np.linalg.norm(tensor - model) / np.linalg.norm(tensor)
        self.assertAlmostEqual(relative_loss(a, b, c, x, y, z), direct, places=10)

    def test_metrics_have_all_preregistered_fields(self):
        a, b, c = generate_random_model(2, 8, 23)
        x, y, z = init_factors(8, 2, 29)
        metrics = compute_metrics(a, b, c, x, y, z)
        required = {
            "relative_loss",
            "coverage_fraction",
            "duplicate_excess",
            "pair_diag_ratio_yz",
            "pair_diag_ratio_xz",
            "pair_diag_ratio_xy",
            "factor_fro_min",
            "factor_fro_max",
            "column_norm_min",
            "column_norm_max",
        }
        self.assertTrue(required.issubset(metrics))

    def test_seed_determinism_and_separation(self):
        first = generate_random_model(2, 8, 31)
        second = generate_random_model(2, 8, 31)
        third = generate_random_model(2, 8, 32)
        self.assertTrue(all(np.array_equal(x, y) for x, y in zip(first, second)))
        self.assertFalse(all(np.array_equal(x, y) for x, y in zip(first, third)))

    def test_source_stagnation_is_reported_but_not_used_as_stop(self):
        result = run_trajectory(
            model="random",
            r=1,
            n=2,
            k=1,
            seed=37,
            max_sweeps=3,
            epsilon=1e-14,
        )
        self.assertIn("would_source_stop", result["rows"][-1])
        self.assertLessEqual(len(result["rows"]), 4)


if __name__ == "__main__":
    unittest.main()
