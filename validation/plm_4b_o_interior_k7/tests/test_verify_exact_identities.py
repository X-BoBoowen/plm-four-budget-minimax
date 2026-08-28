import copy
import math
import pathlib
import sys
import unittest
from decimal import Decimal


ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from verify_exact_identities import (  # noqa: E402
    build_certificate,
    exact_symbolic_checks,
    validate_certificate,
)


class ExactIdentityTests(unittest.TestCase):
    def test_symbolic_identities_and_label1_cancellation(self):
        checks = exact_symbolic_checks()
        self.assertTrue(checks)
        self.assertTrue(all(checks.values()), checks)

    def test_legal_and_strict_interior_boundary_fixtures(self):
        fixtures = [
            ("3", "1", 16, "0.75", "0.5"),
            ("3", "1e-30", 16, "1e-12", "0.5"),
            ("3", "8.99999999999999999999999999999", 16, "1", "0.5"),
            ("4", "2", 1, "1", "1"),
            ("4", "2", 16, "0", "1"),
            ("4", "2", 16, "1", "0"),
            ("4", "2", 16, "1e-20", "0.9"),
            ("4", "2", 16, "0.9", "1e-20"),
        ]
        for args in fixtures:
            with self.subTest(args=args):
                cert = build_certificate(*args, precision=120)
                checks = validate_certificate(cert)
                self.assertTrue(all(checks.values()), checks)

    def test_exact_nonparametric_branch_boundary(self):
        cert = build_certificate("3", "1", 16, "0.75", "0.5", precision=120)
        checks = validate_certificate(cert)
        self.assertEqual(cert["N"] * cert["t"] * cert["t"], Decimal(8))
        self.assertTrue(all(checks.values()), checks)

    def test_rejects_corrupted_common_reference(self):
        cert = build_certificate("3", "1", 16, "0.25", "0.5", precision=120)
        bad = copy.deepcopy(cert)
        bad["reference_label1"][0] += Decimal("1e-40")
        with self.assertRaises(AssertionError):
            validate_certificate(bad)

    def test_rejects_corrupted_raw_normalization(self):
        cert = build_certificate("3", "1", 16, "0.25", "0.5", precision=120)
        bad = copy.deepcopy(cert)
        bad["raw_masses"]["label0_plus"][0] += Decimal("1e-40")
        with self.assertRaises(AssertionError):
            validate_certificate(bad)

    def test_rejects_corrupted_direct_gram(self):
        cert = build_certificate("3", "1", 16, "0.25", "0.5", precision=120)
        bad = copy.deepcopy(cert)
        bad["K1_direct_same"] += Decimal("1e-40")
        with self.assertRaises(AssertionError):
            validate_certificate(bad)

    def test_rejects_hidden_label1_outcome_term(self):
        cert = build_certificate("3", "1", 16, "0.25", "0.5", precision=120)
        bad = copy.deepcopy(cert)
        bad["h1_full"][0] += Decimal("1e-40")
        with self.assertRaises(AssertionError):
            validate_certificate(bad)

    def test_invalid_frozen_domains_are_rejected(self):
        invalid = [
            ("2.9", "1", 16, "0.5", "0.5"),
            ("3", "0", 16, "0.5", "0.5"),
            ("3", "9", 16, "0.5", "0.5"),
            ("3", "1", 0, "0.5", "0.5"),
            ("3", "1", 16, "-0.1", "0.5"),
            ("3", "1", 16, "0.5", "1.1"),
        ]
        for args in invalid:
            with self.subTest(args=args), self.assertRaises(ValueError):
                build_certificate(*args, precision=100)

    def test_log_dictionary_and_analytic_chi_bound_are_finite(self):
        cert = build_certificate("3", "1", 10000, "1", "1", precision=100)
        self.assertTrue(math.isfinite(float(cert["log_p_upper"])))
        self.assertGreaterEqual(cert["log_p_lower"], 64 * cert["N"])
        self.assertLess(cert["chi_upper"], Decimal("1e-200"))


if __name__ == "__main__":
    unittest.main()

