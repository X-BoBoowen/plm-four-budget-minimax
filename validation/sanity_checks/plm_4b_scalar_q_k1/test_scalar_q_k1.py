from fractions import Fraction as F
from pathlib import Path
import sys
import unittest


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from scalar_q_checker import (  # noqa: E402
    capped_certificate,
    old_certificate,
    splice_partition,
)


class ScalarQK1Tests(unittest.TestCase):
    def test_original_registered_counterexample(self):
        cert = old_certificate(F(64), F(1), 1)
        self.assertEqual(cert["d_squared"], F(16))
        self.assertEqual(cert["beta_squared"], F(16))
        self.assertFalse(cert["target_legal"])

    def test_target_cap_repairs_registered_counterexample(self):
        cert = capped_certificate(F(64), F(1), 1)
        self.assertEqual(cert["branch"], "target")
        self.assertEqual(cert["d_squared"], F(9))
        self.assertEqual(cert["beta_squared"], F(9))
        self.assertTrue(cert["all_raw_law_checks"])

    def test_each_cap_branch_can_be_strictly_active(self):
        target = capped_certificate(F(64), F(1), 1)
        envelope = capped_certificate(F(3), F(1, 4), 1)
        variance = capped_certificate(F(3), F(4), 1)
        self.assertEqual(target["branch"], "target")
        self.assertEqual(envelope["branch"], "B0-envelope")
        self.assertEqual(variance["branch"], "variance-envelope")
        self.assertEqual(envelope["d_squared"], F(9, 256))
        self.assertEqual(variance["d_squared"], F(9, 1024))

    def test_exact_n_boundary_grid(self):
        cases = [
            (F(3), F(1)),
            (F(64), F(1)),
            (F(3), F(1, 10**6)),
            (F(3), F(8999, 1000)),
            (F(640), F(1)),
            (F(640), F(102400)),
        ]
        for B0, v0 in cases:
            self.assertLess(v0, B0 * B0)
            for n in (1, 2, 15, 16):
                cert = capped_certificate(B0, v0, n)
                self.assertTrue(cert["all_raw_law_checks"], (B0, v0, n, cert))
                self.assertLessEqual(cert["beta_squared"], F(9))
                self.assertLessEqual(cert["conditional_shift_squared"], F(1, 256 * n))
                self.assertLessEqual(cert["likelihood_h_squared"], F(1, 64 * n))
                self.assertLessEqual(cert["one_sample_chi_squared"], F(1, 64 * n))
                self.assertLessEqual(cert["product_chi_squared_certified"], F(1, 31))
                self.assertLess(cert["product_chi_squared_certified"], F(1, 16))
                self.assertLess(cert["cross_tv_certified"], F(1, 4))
                self.assertGreater(cert["cq_squared"], F(0))

    def test_target_and_atom_equality_are_legal(self):
        target_equality = capped_certificate(F(64), F(1), 1)
        self.assertEqual(target_equality["beta_squared"], F(9))
        atom_equality = capped_certificate(F(3), F(1), 1)
        self.assertEqual(atom_equality["conditional_shift_squared"], F(1, 256))
        self.assertEqual(atom_equality["conditional_probability_interval"], (F(7, 16), F(9, 16)))
        self.assertTrue(atom_equality["all_raw_law_checks"])

    def test_splice_partition_is_exhaustive_and_equality_is_unique(self):
        self.assertEqual(splice_partition(1, "below"), "scalar-small-n")
        self.assertEqual(splice_partition(15, "equal"), "scalar-small-n")
        self.assertEqual(splice_partition(16, "below"), "scalar-small-budget")
        self.assertEqual(splice_partition(16, "equal"), "finite-main")
        self.assertEqual(splice_partition(16, "above"), "finite-main")
        self.assertEqual(splice_partition(100, "below"), "scalar-small-budget")

    def test_fixed_rho_constant_is_positive_and_budget_free(self):
        cert = capped_certificate(F(3), F(8999, 1000), 16)
        self.assertGreater(cert["d_squared"], F(0))
        self.assertEqual(cert["cq_squared"], F(9, 64) * cert["d_squared"])
        self.assertEqual(cert["consumer_cq_over_4_squared"], cert["cq_squared"] / 16)
        self.assertEqual(cert["constant_dependencies"], ("B0", "v_minus"))

    def test_invalid_domain_is_rejected(self):
        with self.assertRaises(ValueError):
            capped_certificate(F(3), F(9), 1)
        with self.assertRaises(ValueError):
            capped_certificate(F(2), F(1), 1)
        with self.assertRaises(ValueError):
            capped_certificate(F(3), F(1), 0)

    def test_exact_rational_boundary_falsifier_sweep(self):
        # This finite sweep is a falsifier, not the continuous-domain proof.
        checked = 0
        for B0 in map(F, (3, 4, 16, 48, 64, 128)):
            variances = {F(1, 10**6), F(1), B0 * B0 - F(1, 10**6)}
            variances.update(B0 * B0 * F(k, 16) for k in range(1, 16))
            for v0 in sorted(v for v in variances if 0 < v < B0 * B0):
                for n in (1, 2, 15, 16, 17, 10**6):
                    cert = capped_certificate(B0, v0, n)
                    self.assertTrue(cert["all_raw_law_checks"], (B0, v0, n))
                    self.assertLess(cert["cross_tv_certified"], F(1, 4))
                    checked += 1
        self.assertEqual(checked, 642)


if __name__ == "__main__":
    unittest.main(verbosity=2)
