from fractions import Fraction
import unittest

import numpy as np

from validation.als_hadamard_k1.src.hadamard_k1 import (
    audit_construction,
    build_construction,
    scaling_record,
)


class GateATests(unittest.TestCase):
    def test_known_b4_l4_construction_has_all_exact_gate_a_certificates(self):
        construction = build_construction(b=4, L=4, numeric="fraction")
        report = audit_construction(**construction)

        self.assertEqual(report["dimensions"], {"b": 4, "ell": 2, "s": 8, "r": 16, "k": 32})
        self.assertEqual(report["reconstruction_max_abs"], 0)
        self.assertEqual(report["relative_loss_squared"], Fraction(1, 2))
        self.assertEqual(report["gram_qr_max_abs"], 0)
        self.assertEqual(report["gram_pr_max_abs"], 0)
        self.assertEqual(report["gram_pq_max_abs"], 0)
        self.assertEqual(report["gram_qr_eigenvalue"], Fraction(1, 1))
        self.assertEqual(report["gram_pr_eigenvalue"], Fraction(1, 4))
        self.assertEqual(report["gram_pq_eigenvalue"], Fraction(1, 4))
        self.assertEqual(report["gram_qr_multiplicity"], 32)
        self.assertEqual(report["gram_pr_multiplicity"], 32)
        self.assertEqual(report["gram_pq_multiplicity"], 32)
        self.assertEqual(report["p_update_max_abs"], 0)
        self.assertEqual(report["q_update_max_abs"], 0)
        self.assertEqual(report["r_update_max_abs"], 0)

    def test_deliberately_rescaled_p_column_is_rejected_by_independent_residuals(self):
        construction = build_construction(b=4, L=4, numeric="fraction")
        bad_p = construction["P"].copy()
        bad_p[:, 0] = 2 * bad_p[:, 0]
        construction["P"] = bad_p

        report = audit_construction(**construction)

        self.assertGreater(report["reconstruction_max_abs"], 0)
        self.assertGreater(report["p_update_max_abs"], 0)

    def test_fraction_and_float_reports_agree_for_gate_a_residuals(self):
        exact = audit_construction(**build_construction(b=4, L=4, numeric="fraction"))
        floating = audit_construction(**build_construction(b=4, L=4, numeric="float"))

        keys = (
            "reconstruction_max_abs",
            "relative_loss_squared",
            "gram_qr_max_abs",
            "gram_pr_max_abs",
            "gram_pq_max_abs",
            "p_update_max_abs",
            "q_update_max_abs",
            "r_update_max_abs",
        )
        for key in keys:
            self.assertTrue(np.isclose(float(exact[key]), float(floating[key]), atol=1e-12, rtol=0))

    def test_scaling_identity_and_limits_are_reported_without_grid_claims(self):
        records = [scaling_record(b=4**m, L=4) for m in range(1, 8)]

        for record in records:
            self.assertEqual(record["log2_r"], 1 + record["log2_b"] + record["b"] // record["L"])
            self.assertEqual(
                record["ratio_k_over_r_log2r"],
                Fraction(record["b"], 2 * record["log2_r"]),
            )
            self.assertEqual(record["ratio_k_over_r_squared"], Fraction(1, 4 * record["ell"]))

        self.assertGreater(
            float(records[-1]["ratio_k_over_r_log2r"]),
            float(records[0]["ratio_k_over_r_log2r"]),
        )
        self.assertLess(abs(float(records[-1]["ratio_k_over_r_log2r"]) - 2.0), 0.01)
        self.assertLess(
            float(records[-1]["ratio_k_over_r_squared"]),
            float(records[0]["ratio_k_over_r_squared"]),
        )


if __name__ == "__main__":
    unittest.main()
