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
    def test_all_symbolic_identities_vanish(self):
        checks = exact_symbolic_checks()
        self.assertTrue(checks)
        self.assertTrue(all(checks.values()), checks)

    def test_legal_and_boundary_fixtures_pass(self):
        fixtures = [
            (3.0, 1.0, 16, 0.5, 1.0),
            (3.0, 1.0e-8, 16, 0.5, 1.0e-6),
            (3.0, 8.999999, 16, 0.5, 1.0),
            (4.0, 2.0, 1, 1.0, 1.0),
            (4.0, 2.0, 16, 0.0, 1.0),
            (4.0, 2.0, 16, 0.5, 0.0),
            (4.0, 2.0, 16, 0.5, 1.0e-8),
            (4.0, 2.0, 16, 0.5, 1.0),
        ]
        for args in fixtures:
            with self.subTest(args=args):
                cert = build_certificate(*args, precision=100)
                checks = validate_certificate(cert)
                self.assertTrue(all(checks.values()), checks)

    def test_exact_branch_boundary_passes(self):
        n = 16
        s = n ** (-0.25)
        cert = build_certificate(3.0, 1.0, n, s, 0.75, precision=100)
        checks = validate_certificate(cert)
        self.assertTrue(all(checks.values()), checks)

    def test_rejects_corrupted_common_reference(self):
        cert = build_certificate(3.0, 1.0, 16, 0.5, 0.25, precision=100)
        bad = copy.deepcopy(cert)
        bad["reference_label1"][0] += Decimal("1e-20")
        self.assertNotEqual(bad["reference_label1"][0], cert["reference_label1"][0])
        with self.assertRaises(AssertionError):
            validate_certificate(bad)

    def test_rejects_corrupted_mass_normalization(self):
        cert = build_certificate(3.0, 1.0, 16, 0.5, 0.25, precision=100)
        bad = copy.deepcopy(cert)
        bad["raw_masses"]["label0_plus"][0] += Decimal("1e-20")
        self.assertNotEqual(
            bad["raw_masses"]["label0_plus"][0],
            cert["raw_masses"]["label0_plus"][0],
        )
        with self.assertRaises(AssertionError):
            validate_certificate(bad)

    def test_rejects_corrupted_direct_gram(self):
        cert = build_certificate(3.0, 1.0, 16, 0.5, 0.25, precision=100)
        bad = copy.deepcopy(cert)
        bad["K0_direct"] += Decimal("1e-20")
        self.assertNotEqual(bad["K0_direct"], cert["K0_direct"])
        with self.assertRaises(AssertionError):
            validate_certificate(bad)

    def test_log_dictionary_size_is_finite_without_materialization(self):
        cert = build_certificate(3.0, 1.0, 10_000, 1.0, 1.0, precision=80)
        self.assertTrue(math.isfinite(float(cert["log_p_upper"])))
        self.assertGreaterEqual(cert["log_p_lower"], 64 * cert["N"])


if __name__ == "__main__":
    unittest.main()
