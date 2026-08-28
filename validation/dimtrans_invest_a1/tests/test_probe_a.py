import json
import math
from pathlib import Path
import sys
import tempfile
import unittest

import numpy as np

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

from probe_a import compositions, frozen_masses, solve_primal, validate_mass
from run_probe_a import main as run_probe_a


class ProbeATests(unittest.TestCase):
    def test_all_legal_counts_and_batch_budget(self):
        self.assertEqual(len(compositions(4, 4)), 35)
        masses = frozen_masses()
        self.assertLessEqual(len(masses), 900)
        self.assertEqual(len({tuple(np.round(p, 14)) for _, p in masses}), len(masses))
        self.assertTrue(any(np.max(np.abs(p - 0.25)) == 0 for _, p in masses))

    def test_known_valid_and_invalid_mass(self):
        validate_mass(np.full(4, 0.25))
        with self.assertRaises(ValueError):
            validate_mass(np.array([0.5, 0.5, 0.0, 0.0]))
        with self.assertRaises(ValueError):
            validate_mass(np.array([0.2, 0.2, 0.2, 0.2]))

    def test_uniform_sdp_reports_independent_residuals(self):
        result = solve_primal(np.full(4, 0.25), solver="CLARABEL")
        self.assertIn(result["status"], {"optimal", "optimal_inaccurate"})
        self.assertAlmostEqual(result["value"], 0.0, delta=2e-7)
        for field in ("simplex_residual", "psd_residual", "mass_residual"):
            self.assertIn(field, result)
            self.assertTrue(math.isfinite(result[field]))
            self.assertLessEqual(result[field], 1e-8)

    def test_runner_no_write_mode(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "should_not_exist.json"
            code = run_probe_a(["--no-write", "--limit", "1", "--output", str(output)])
            self.assertEqual(code, 0)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()

