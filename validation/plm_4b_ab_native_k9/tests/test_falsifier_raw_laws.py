"""Independent raw-law falsifier tests.

These tests catch a falsifier that overlooks a broken reference identity,
public-interface leak, boundary failure, or one-observation distinguisher.
"""

from fractions import Fraction
from pathlib import Path
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import falsifier_raw_laws as falsifier  # noqa: E402


class IndependentFalsifierTests(unittest.TestCase):
    def test_exact_central_fixture_has_no_failed_constraint(self):
        report = falsifier.run_falsifier(B0=3, v0=1, a=1, b=1, n=16)
        self.assertTrue(report["all_constraints"])
        self.assertIsNone(report["first_failure"])

    def test_boundaries_do_not_silently_strengthen_strict_interior(self):
        fixtures = (
            (3, Fraction(1, 10**6), 1, 1, 16),
            (3, Fraction(2999**2, 1000**2), 1, 1, 16),
            (3, 1, 0, 1, 16),
            (3, 1, 1, 0, 16),
            (3, 1, 1, 1, 1),
            (3, 1, 1, 1, 15),
        )
        for B0, v0, a, b, n in fixtures:
            with self.subTest(v0=v0, a=a, b=b, n=n):
                self.assertTrue(
                    falsifier.run_falsifier(B0=B0, v0=v0, a=a, b=b, n=n)[
                        "all_constraints"
                    ]
                )

    def test_corrupted_reference_is_found(self):
        report = falsifier.run_falsifier(
            B0=3, v0=1, a=1, b=1, n=16, delta_multiplier=2
        )
        self.assertFalse(report["common_reference"])
        self.assertIsNotNone(report["first_failure"])

    def test_public_dictionary_leak_is_found(self):
        report = falsifier.run_falsifier(
            B0=3,
            v0=1,
            a=1,
            b=1,
            n=16,
            public_gmu=("0", "phi_1"),
        )
        self.assertFalse(report["public_interface"])

    def test_one_observation_mixtures_have_identical_signature(self):
        report = falsifier.run_falsifier(B0=3, v0=1, a=1, b=1, n=16)
        self.assertEqual(report["one_observation_signature_0"], report["one_observation_signature_1"])


if __name__ == "__main__":
    unittest.main()
