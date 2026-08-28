"""Behavioral tests for the frozen K9 exact-variance certificate.

Each test names a concrete mathematical break: wrong scaling, wrong moment,
reference drift, Gram inconsistency, leaked public information, or an invalid
all-n branch.  Literal fixtures are hand-derived and do not call the verifier
to construct their expected values.
"""

from fractions import Fraction
from pathlib import Path
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import verify_exact_identities as verify  # noqa: E402


class FrozenFixtureTests(unittest.TestCase):
    def setUp(self):
        self.fx = verify.make_rational_fixture(B0=3, v0=1, a=1, b=1, n=16)

    def test_frozen_constants_catch_wrong_scaling(self):
        self.assertEqual(self.fx["m_rho"], Fraction(1, 64))
        self.assertEqual(self.fx["L"], Fraction(33, 32))
        self.assertEqual(self.fx["eta"], Fraction(1, 256))
        self.assertEqual(self.fx["gamma"], Fraction(1, 512))
        self.assertEqual(self.fx["Delta"], Fraction(1, 65536))
        self.assertEqual(self.fx["kappa"], Fraction(32769, 16777216))

    def test_three_point_channel_catches_wrong_variance(self):
        probs = verify.treatment_probabilities(self.fx, self.fx["eta"])
        self.assertEqual(probs[1], Fraction(65801, 139392))
        self.assertEqual(probs[-1], Fraction(65273, 139392))
        self.assertEqual(probs[0], Fraction(4159, 69696))
        cert = verify.treatment_moments(self.fx, self.fx["eta"])
        self.assertEqual(cert["total"], 1)
        self.assertEqual(cert["mean"], Fraction(1, 256))
        self.assertEqual(cert["variance"], 1)

    def test_raw_atom_catches_outcome_channel_drift(self):
        got = verify.raw_mass(self.fx, label=0, z=1, tau_sign=1, r=1)
        want = Fraction(65801 * 769, 139392 * 1536)
        self.assertEqual(got, want)

    def test_common_reference_catches_label_or_sign_drift(self):
        for tau_sign in (-1, 0, 1):
            for r in (-1, 1):
                q = verify.common_reference(self.fx, tau_sign, r)
                for label in (0, 1):
                    mixed = sum(
                        verify.raw_mass(self.fx, label, z, tau_sign, r)
                        for z in (-1, 1)
                    ) / 2
                    self.assertEqual(mixed, q)
                self.assertGreater(q, 0)

    def test_moment_matching_catches_wrong_kappa(self):
        cert = verify.moment_matching(self.fx)
        self.assertEqual(cert["EY0"], self.fx["gamma"])
        self.assertEqual(cert["EY1"], self.fx["gamma"])
        self.assertEqual(cert["ETY0"], self.fx["eta"] * self.fx["gamma"])
        self.assertEqual(cert["ETY1"], self.fx["eta"] * self.fx["gamma"])

    def test_centering_and_independent_gram_catch_kernel_mismatch(self):
        for label in (0, 1):
            self.assertEqual(verify.likelihood_center(self.fx, label), 0)
            energy = verify.likelihood_energy(self.fx, label)
            self.assertEqual(
                verify.direct_raw_gram(self.fx, label, same_coordinate=True, sign_product=1),
                energy,
            )
            self.assertEqual(
                verify.direct_raw_gram(self.fx, label, same_coordinate=True, sign_product=-1),
                -energy,
            )
            self.assertEqual(
                verify.direct_raw_gram(self.fx, label, same_coordinate=False, sign_product=1),
                0,
            )

    def test_kernel_bounds_catch_insufficient_exponent(self):
        S = self.fx["a"] ** 2 + self.fx["b"] ** 2
        self.assertLessEqual(verify.likelihood_energy(self.fx, 0), S / 32)
        self.assertLessEqual(verify.likelihood_energy(self.fx, 1), S / 8)
        self.assertLess(verify.log_mixture_chi_square_upper(self.fx, 0), -511)
        self.assertLess(verify.log_mixture_chi_square_upper(self.fx, 1), -511)

    def test_corrupted_delta_is_rejected(self):
        bad = verify.make_rational_fixture(
            B0=3, v0=1, a=1, b=1, n=16, delta_override=Fraction(1, 32768)
        )
        self.assertFalse(verify.audit_fixture(bad)["common_reference"])

    def test_corrupted_kappa_is_rejected(self):
        bad = verify.make_rational_fixture(
            B0=3, v0=1, a=1, b=1, n=16, kappa_override=Fraction(1, 512)
        )
        self.assertFalse(verify.audit_fixture(bad)["moment_matching"])

    def test_public_latent_dictionary_leak_is_rejected(self):
        self.assertTrue(verify.audit_public_interface(("0",), ("0",)))
        self.assertFalse(verify.audit_public_interface(("0", "phi_1"), ("0",)))
        self.assertFalse(verify.audit_public_interface(("0",), ("0", "label_1")))

    def test_all_n_branch_partition_catches_a_gap(self):
        self.assertEqual(verify.closure_branch(n=1, a=1, b=1), "native_q_small_n")
        self.assertEqual(verify.closure_branch(n=15, a=1, b=1), "native_q_small_n")
        self.assertEqual(verify.closure_branch(n=16, a=1, b=1), "nonparametric")
        self.assertEqual(verify.closure_branch(n=16, a=0, b=1), "trivial_ab_zero")
        self.assertEqual(verify.closure_branch(n=16, a=Fraction(1, 10), b=Fraction(1, 10)), "native_q_small_budget")


if __name__ == "__main__":
    unittest.main()
