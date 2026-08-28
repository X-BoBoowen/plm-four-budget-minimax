import unittest
from fractions import Fraction as F

from exact_orientation_check import (
    centered_channel_kernel,
    closed_form_chi2,
    enumerated_chi2,
    orientation_parameters,
    raw_cell_mass,
)


class ExactOrientationTests(unittest.TestCase):
    def test_outcome_approx_orientation_has_common_observed_channel(self):
        pars = orientation_parameters("O", primary=F(1, 2), capacity=F(1, 4))
        self.assertEqual(pars["gamma"], F(1, 128))
        self.assertEqual(pars["secondary"], F(1, 4))
        self.assertEqual(pars["delta"], F(1, 512))
        for label in (0, 1):
            for phi in (-1, 1):
                masses = [
                    raw_cell_mass("O", label, t, y, phi, pars)
                    for t in (-1, 1)
                    for y in (-1, 1)
                ]
                self.assertEqual(sum(masses), F(1))
                self.assertTrue(all(m >= 0 for m in masses))
                self.assertEqual(
                    sum(t * y * raw_cell_mass("O", label, t, y, phi, pars)
                        for t in (-1, 1) for y in (-1, 1)),
                    pars["delta"],
                )

    def test_outcome_approx_alternative_kernel_cancels_exactly(self):
        pars = orientation_parameters("O", primary=F(1, 2), capacity=F(1, 4))
        gamma, delta = pars["gamma"], pars["delta"]
        k1 = centered_channel_kernel(delta, gamma, delta * gamma)
        self.assertEqual(k1, gamma * gamma)

    def test_propensity_approx_orientation_is_safe_and_common(self):
        pars = orientation_parameters("P", primary=F(1, 2), capacity=F(1, 4))
        self.assertEqual(pars["gamma"], F(1, 128))
        self.assertEqual(pars["secondary"], F(1, 16))
        self.assertEqual(pars["delta"], F(1, 2048))
        self.assertGreaterEqual(1 - pars["secondary"] ** 2, F(15, 16))
        for label in (0, 1):
            for phi in (-1, 1):
                masses = [
                    raw_cell_mass("P", label, t, y, phi, pars)
                    for t in (-1, 1)
                    for y in (-1, 1)
                ]
                self.assertEqual(sum(masses), F(1))
                self.assertTrue(all(m >= 0 for m in masses))
                self.assertEqual(
                    sum(t * y * raw_cell_mass("P", label, t, y, phi, pars)
                        for t in (-1, 1) for y in (-1, 1)),
                    pars["delta"],
                )

    def test_propensity_approx_kernels_match_closed_forms(self):
        pars = orientation_parameters("P", primary=F(1, 2), capacity=F(1, 4))
        gamma = pars["gamma"]
        eta = pars["secondary"]
        delta = pars["delta"]
        self.assertEqual(
            centered_channel_kernel(delta, eta, gamma),
            (eta * eta + gamma * gamma - 2 * delta * eta * gamma)
            / (1 - delta * delta),
        )
        self.assertEqual(
            centered_channel_kernel(delta, 0, gamma),
            gamma * gamma / (1 - delta * delta),
        )

    def test_full_component_enumeration_matches_closed_form(self):
        for orientation in ("O", "P"):
            pars = orientation_parameters(
                orientation, primary=F(1, 2), capacity=F(1, 4)
            )
            for label in (0, 1):
                exact = enumerated_chi2(orientation, label, sample_size=2, pars=pars)
                formula = closed_form_chi2(orientation, label, sample_size=2, pars=pars)
                self.assertEqual(exact, formula)


if __name__ == "__main__":
    unittest.main()
