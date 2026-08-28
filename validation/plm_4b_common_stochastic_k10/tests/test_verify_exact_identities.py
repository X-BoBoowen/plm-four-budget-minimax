"""Behavior tests for the frozen K10 exact-identity checker.

Every expected constant below is hand-derived from the frozen specification.
The checker must reject realistic mutations, not merely reproduce source text.
"""

from fractions import Fraction
from pathlib import Path
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import verify_exact_identities as verify  # noqa: E402


class FrozenK10FixtureTests(unittest.TestCase):
    def setUp(self):
        self.fx = verify.make_fixture(B0=3, v0=1, s=1, t=1, n=16)

    def test_three_point_channel_has_exact_mean_and_variance(self):
        for mean in (self.fx["gamma"], -self.fx["gamma"]):
            moments = verify.treatment_moments(self.fx, mean)
            self.assertEqual(moments["total"], 1)
            self.assertEqual(moments["mean"], mean)
            self.assertEqual(moments["variance"], 1)

    def test_raw_atoms_normalize_and_satisfy_native_moments(self):
        report = verify.audit_fixture(self.fx)
        for key in (
            "channel",
            "equal_variance",
            "raw_normalization",
            "outcome_positivity",
            "plm_moments",
            "boundedness",
        ):
            with self.subTest(key=key):
                self.assertTrue(report[key])

    def test_common_reference_rejects_wrong_delta(self):
        self.assertTrue(verify.audit_fixture(self.fx)["common_reference"])
        corrupted = verify.make_fixture(
            B0=3, v0=1, s=1, t=1, n=16, delta_multiplier=2
        )
        self.assertFalse(verify.audit_fixture(corrupted)["common_reference"])

    def test_zero_treatment_atom_is_checked_without_division(self):
        alpha, xi = verify.alpha_xi(self.fx, 0)
        self.assertGreater(alpha, 0)
        self.assertEqual(xi, 0)
        self.assertEqual(
            self.fx["Delta"] * alpha * verify.tau(self.fx, 0),
            xi * self.fx["eta"],
        )

    def test_exact_membership_and_label_blind_public_classes(self):
        report = verify.public_class_audit(self.fx)
        self.assertTrue(report["label_blind"])
        self.assertTrue(report["all_truths_members"])
        self.assertTrue(report["zero_approximation"])
        self.assertEqual(report["pi_size"], "2p")
        self.assertEqual(report["mu_size"], "2p+1")

        leaked = verify.public_class_audit(self.fx, public_label=0)
        self.assertFalse(leaked["label_blind"])

    def test_dual_budget_uses_minimum_budget(self):
        fixtures = (
            verify.make_fixture(B0=3, v0=1, s=1, t=Fraction(1, 8), n=4096),
            verify.make_fixture(B0=3, v0=1, s=Fraction(1, 8), t=1, n=4096),
            verify.make_fixture(B0=3, v0=1, s=1, t=1, n=16),
        )
        for fx in fixtures:
            with self.subTest(s=fx["s"], t=fx["t"]):
                report = verify.stochastic_budget_bounds(fx)
                self.assertTrue(report["log_cardinality"])
                self.assertTrue(report["outcome"])
                self.assertTrue(report["propensity"])
                self.assertLess(report["outcome_ratio"], fx["s"])
                self.assertLess(report["propensity_ratio"], fx["t"])

    def test_zero_budget_degeneracy_is_explicit(self):
        for s, t in ((0, 1), (1, 0), (0, 0)):
            fx = verify.make_fixture(B0=3, v0=1, s=s, t=t, n=16)
            report = verify.stochastic_budget_bounds(fx)
            self.assertEqual(fx["w"], 0)
            self.assertTrue(report["degenerate_zero"])
            self.assertEqual(fx["gamma"], 0)
            self.assertEqual(fx["eta"], 0)
            self.assertEqual(fx["Delta"], 0)

    def test_likelihoods_center_and_satisfy_frozen_energy_bounds(self):
        w2 = self.fx["w"] ** 2
        self.assertEqual(verify.likelihood_center(self.fx, 0), 0)
        self.assertEqual(verify.likelihood_center(self.fx, 1), 0)
        self.assertLessEqual(verify.likelihood_energy(self.fx, 0), w2 / 9)
        self.assertLessEqual(verify.likelihood_energy(self.fx, 1), w2 / 256)

    def test_g1_and_independent_g2_agree_on_all_blocks(self):
        for label in (0, 1):
            energy = verify.likelihood_energy(self.fx, label)
            self.assertEqual(
                verify.direct_raw_gram(
                    self.fx, label, same_coordinate=True, sign_product=1
                ),
                energy,
            )
            self.assertEqual(
                verify.direct_raw_gram(
                    self.fx, label, same_coordinate=True, sign_product=-1
                ),
                -energy,
            )
            self.assertEqual(
                verify.direct_raw_gram(
                    self.fx, label, same_coordinate=False, sign_product=1
                ),
                0,
            )

    def test_target_separation_has_the_frozen_scale(self):
        expected = (
            self.fx["m_rho"]
            * self.fx["w"] ** 2
            / (1024 * (self.fx["v0"] + self.fx["gamma"] ** 2))
        )
        self.assertEqual(self.fx["Delta"], expected)
        self.assertGreaterEqual(
            self.fx["Delta"],
            self.fx["m_rho"]
            * self.fx["w"] ** 2
            / (1024 * (self.fx["v0"] + self.fx["m_rho"] ** 2 / 16)),
        )

    def test_frozen_exponent_supports_the_declared_divergence_margin(self):
        boundary = verify.make_fixture(B0=3, v0=1, s=Fraction(1, 2), t=1, n=16)
        self.assertEqual(boundary["w"] ** 2, Fraction(1, 4))
        for label in (0, 1):
            self.assertLessEqual(verify.log_chi_square_upper(boundary, label), -511)

    def test_all_n_partition_has_no_gap(self):
        self.assertEqual(verify.closure_branch(n=1, s=1, t=1), "native_q_small_n")
        self.assertEqual(verify.closure_branch(n=15, s=1, t=1), "native_q_small_n")
        self.assertEqual(verify.closure_branch(n=16, s=1, t=1), "nonparametric")
        self.assertEqual(verify.closure_branch(n=16, s=0, t=1), "trivial_w_zero")
        self.assertEqual(
            verify.closure_branch(n=16, s=Fraction(1, 10), t=1),
            "native_q_small_budget",
        )


if __name__ == "__main__":
    unittest.main()
