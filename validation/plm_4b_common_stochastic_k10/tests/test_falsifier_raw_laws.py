"""Hostile tests for the independent K10 raw-law falsifier.

This suite deliberately does not import the forward checker.  It asks a
second implementation to reconstruct the six atoms from the conditionals,
to cover the frozen boundary cases, and to reject three realistic corruptions.
"""

from fractions import Fraction
from pathlib import Path
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import falsifier_raw_laws as hostile  # noqa: E402


class HostileRawLawTests(unittest.TestCase):
    def test_reconstructs_all_six_atoms_and_native_constraints(self):
        fixture = hostile.build_raw_fixture(B0=3, v0=1, s=1, t=1, n=16)
        audit = hostile.audit_raw_fixture(fixture)
        self.assertEqual(audit["atom_count_per_sign_label"], 6)
        for name in (
            "normalization",
            "positivity",
            "exact_variance",
            "plm",
            "common_reference",
            "target",
            "public_classes",
            "coordinate_pairing",
        ):
            with self.subTest(name=name):
                self.assertTrue(audit["exact_certificates"][name])
        self.assertEqual(audit["first_failure"], None)

    def test_budget_and_sample_boundaries_are_exhaustive(self):
        cases = (
            (1, 1, 1, "native_q_small_n"),
            (15, 1, 1, "native_q_small_n"),
            (16, 1, 1, "nonparametric"),
            (16, 0, 1, "trivial_w_zero"),
            (16, 1, 0, "trivial_w_zero"),
            (16, Fraction(1, 10), Fraction(1, 10), "native_q_small_budget"),
            (4096, Fraction(1, 8), 1, "nonparametric"),
            (4096, 1, Fraction(1, 8), "nonparametric"),
        )
        for n, s, t, expected in cases:
            with self.subTest(n=n, s=s, t=t):
                fixture = hostile.build_raw_fixture(B0=3, v0=1, s=s, t=t, n=n)
                self.assertEqual(hostile.all_n_branch(fixture), expected)

    def test_strict_interior_variance_extremes_remain_legal(self):
        fixtures = (
            hostile.build_raw_fixture(B0=3, v0=Fraction(1, 10**6), s=1, t=1, n=16),
            hostile.build_raw_fixture(
                B0=3, v0=Fraction(2999**2, 1000**2), s=1, t=1, n=16
            ),
        )
        for fixture in fixtures:
            with self.subTest(v0=fixture["v0"]):
                audit = hostile.audit_raw_fixture(fixture)
                self.assertTrue(audit["exact_certificates"]["positivity"])
                self.assertTrue(audit["exact_certificates"]["exact_variance"])
                self.assertTrue(audit["exact_certificates"]["envelope"])

    def test_wrong_delta_is_caught_atomwise(self):
        fixture = hostile.build_raw_fixture(
            B0=3, v0=1, s=1, t=1, n=16, delta_multiplier=2
        )
        audit = hostile.audit_raw_fixture(fixture)
        self.assertFalse(audit["exact_certificates"]["common_reference"])
        self.assertEqual(audit["first_failure"], "common_reference")

    def test_label_dependent_public_class_is_caught(self):
        fixture = hostile.build_raw_fixture(
            B0=3, v0=1, s=1, t=1, n=16, public_class_mode="label_dependent"
        )
        audit = hostile.audit_raw_fixture(fixture)
        self.assertFalse(audit["exact_certificates"]["public_classes"])
        self.assertEqual(audit["first_failure"], "public_classes")

    def test_coordinate_pairing_corruption_is_caught(self):
        fixture = hostile.build_raw_fixture(
            B0=3, v0=1, s=1, t=1, n=16, coordinate_pairing=False
        )
        audit = hostile.audit_raw_fixture(fixture)
        self.assertFalse(audit["exact_certificates"]["coordinate_pairing"])
        self.assertEqual(audit["first_failure"], "coordinate_pairing")

    def test_public_dictionary_attack_is_bounded_for_arbitrary_learners(self):
        fixture = hostile.build_raw_fixture(B0=3, v0=1, s=1, t=1, n=16)
        attack = hostile.public_dictionary_attack_audit(fixture)
        self.assertEqual(attack["public_information"], "full_two_class_dictionary")
        self.assertTrue(attack["exact_analytic"]["covers_arbitrary_borel_estimator"])
        self.assertLess(attack["exact_analytic"]["cross_tv_upper_float"], 0.25)
        self.assertEqual(attack["heuristic"]["status"], "NONCERTIFYING_REDUCED_DICTIONARY")
        self.assertFalse(attack["heuristic"]["used_as_proof"])


if __name__ == "__main__":
    unittest.main()
