from fractions import Fraction as F
import math
import unittest

from exact_mixture_check import (
    channel_kernel,
    closed_chi_square,
    raw_pair_inner_product,
    enumerate_mixture_chi_square,
)


class ExactMixtureCheckTests(unittest.TestCase):
    def test_channel_kernel_catches_missing_delta_cross_term(self):
        self.assertEqual(
            channel_kernel(F(1, 8), F(1, 4), F(1, 6), F(1, 32)),
            F(19, 341),
        )

    def test_alternative_kernel_catches_failure_of_exact_simplification(self):
        gamma = F(1, 256)
        delta = F(1, 1024)
        self.assertEqual(
            channel_kernel(gamma, delta * gamma, delta * gamma, delta),
            F(1, 65536),
        )

    def test_closed_form_catches_missing_minus_one_for_p_one(self):
        self.assertEqual(closed_chi_square(2, 1, F(1, 4)), F(1, 16))

    def test_raw_equal_coordinate_equal_sign_catches_wrong_sign_count(self):
        got = raw_pair_inner_product(
            p=2,
            j=0,
            sigma=1,
            j_prime=0,
            sigma_prime=1,
            gamma=F(1, 2),
            b=F(0),
            delta=F(0),
        )
        self.assertEqual(got, F(5, 4))

    def test_raw_equal_coordinate_opposite_sign_catches_sign_erasure(self):
        got = raw_pair_inner_product(
            p=2,
            j=0,
            sigma=1,
            j_prime=0,
            sigma_prime=-1,
            gamma=F(1, 2),
            b=F(0),
            delta=F(0),
        )
        self.assertEqual(got, F(3, 4))

    def test_raw_different_coordinates_catches_spurious_cross_coordinate_term(self):
        got = raw_pair_inner_product(
            p=2,
            j=0,
            sigma=1,
            j_prime=1,
            sigma_prime=1,
            gamma=F(1, 2),
            b=F(0),
            delta=F(0),
        )
        self.assertEqual(got, F(1))

    def test_full_4p_squared_enumeration_catches_normalization_error(self):
        got = enumerate_mixture_chi_square(
            N=2, p=2, gamma=F(1, 2), b=F(0), delta=F(0)
        )
        self.assertEqual(got, F(1, 32))

    def test_odd_N_enumeration_catches_accidental_even_N_assumption(self):
        got = enumerate_mixture_chi_square(
            N=3, p=3, gamma=F(1, 2), b=F(0), delta=F(0)
        )
        self.assertEqual(got, F(1, 16))

    def test_rho_quarter_boundary_catches_core_parameter_transcription(self):
        rho = F(1, 4)
        gamma = rho / 64
        delta = rho * rho / 64
        b = delta * gamma
        exact = enumerate_mixture_chi_square(2, 2, gamma, b, delta)
        expected = closed_chi_square(2, 2, gamma * gamma)
        self.assertEqual(exact, expected)

    def test_rational_float_consistency_catches_conversion_mistake(self):
        exact = enumerate_mixture_chi_square(
            N=3, p=2, gamma=F(1, 8), b=F(1, 16), delta=F(1, 32)
        )
        kernel = channel_kernel(F(1, 8), F(1, 16), F(1, 16), F(1, 32))
        floating = (
            ((1.0 + float(kernel)) ** 3 + (1.0 - float(kernel)) ** 3) / 2.0
            - 1.0
        ) / 2.0
        self.assertTrue(math.isclose(float(exact), floating, rel_tol=1e-14, abs_tol=1e-14))

    def test_invalid_reference_delta_catches_zero_denominator(self):
        with self.assertRaises(ValueError):
            channel_kernel(F(1, 8), F(0), F(0), F(1))


if __name__ == "__main__":
    unittest.main(verbosity=2)
