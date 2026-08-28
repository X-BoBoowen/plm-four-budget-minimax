from fractions import Fraction
import unittest

from validation.als_hadamard_k1.correction.src.independent_exact import (
    compute_exact_certificate,
)


class IndependentExactCertificateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.certificate = compute_exact_certificate()

    def test_raw_walsh_and_hessian_blocks_match_hand_derived_values(self):
        certificate = self.certificate
        self.assertEqual(certificate["dimensions"], {
            "b": 4,
            "L": 4,
            "ell": 2,
            "r": 16,
            "k": 32,
            "mode_dimension": 512,
            "parameter_dimension": 1536,
        })
        self.assertEqual(
            certificate["walsh_values"],
            (Fraction(-1, 2), Fraction(1, 2)),
        )
        self.assertEqual(certificate["scaled_hessian_diagonal"], (64, 16, 16))
        self.assertEqual(certificate["hessian_diagonal_residual"], 0)
        self.assertEqual(certificate["hessian_symmetry_residual"], 0)

    def test_every_standard_basis_vector_satisfies_exact_idempotence(self):
        certificate = self.certificate
        self.assertEqual(certificate["standard_basis_checked"], 1536)
        self.assertEqual(certificate["idempotence_residual"], 0)

    def test_explicit_tangent_basis_is_fixed_and_independent(self):
        certificate = self.certificate
        self.assertEqual(certificate["tangent_count"], 256)
        self.assertEqual(certificate["tangent_fixed_residual"], 0)
        self.assertTrue(certificate["tangent_unique_qr_pivots"])

    def test_explicit_normal_complement_is_killed_and_independent(self):
        certificate = self.certificate
        self.assertEqual(certificate["normal_count"], 1280)
        self.assertEqual(certificate["normal_killed_residual"], 0)
        self.assertTrue(certificate["normal_unique_coordinate_pivots"])
        self.assertEqual(certificate["p_input_basis_killed"], 512)

    def test_rank_nullity_range_kernel_and_minimal_polynomial_are_exact(self):
        certificate = self.certificate
        self.assertEqual(certificate["direct_sum_dimension"], 1536)
        self.assertEqual(certificate["rank"], 256)
        self.assertEqual(certificate["nullity"], 1280)
        self.assertEqual(certificate["range_equals_tangent"], True)
        self.assertEqual(certificate["kernel_equals_normal_complement"], True)
        self.assertEqual(certificate["minimal_polynomial"], "x(x-1)")
        self.assertEqual(certificate["extra_jordan_chain"], False)

    def test_hostile_cross_block_missing_and_order_vectors_are_covered(self):
        certificate = self.certificate
        self.assertEqual(certificate["cross_block_q_residual"], 0)
        self.assertEqual(certificate["cross_block_r_residual"], 0)
        self.assertEqual(certificate["missing_joint_linear_residual"], 0)
        self.assertTrue(certificate["sequential_order_audited"])


if __name__ == "__main__":
    unittest.main()
