import sys
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC))

from critadam_k0 import (  # noqa: E402
    EVIDENCE_CERTIFIED_INTERVAL,
    EVIDENCE_EXACT_ANALYTIC,
    EVIDENCE_FLOATING_LOCATOR,
    ScaledState,
    certificate_eligible,
    first_step_closed_form,
    f_value,
    gradient,
    gradient_ratio,
    initial_state,
    is_stationary,
    locate,
    parameters,
    raw_step,
    step,
)


class FrozenFamilyTests(unittest.TestCase):
    def test_endpoint_value_and_gradient_match(self):
        p = parameters(10, dps=100)
        self.assertAlmostEqual(float(f_value(p, p.a)), 10.0, places=13)
        self.assertAlmostEqual(float(f_value(p, -p.a)), 10.0, places=13)
        self.assertAlmostEqual(float(gradient_ratio(p, p.a)), 1.0, places=13)
        self.assertAlmostEqual(float(gradient_ratio(p, -p.a)), -1.0, places=13)

    def test_outer_branch_is_clipped_not_unbounded_tangent(self):
        p = parameters(10, dps=100)
        delta = p.r / 4
        self.assertEqual(gradient_ratio(p, p.a + delta), p.one)
        self.assertEqual(gradient_ratio(p, -p.a - delta), -p.one)
        # An illegal unclipped tangent would exceed M immediately to the right.
        self.assertGreater(p.tan(p.a + delta) / p.M, p.one)

    def test_family_is_even_and_gradient_is_odd(self):
        p = parameters(10, dps=100)
        x = p.a / 3
        self.assertAlmostEqual(float(f_value(p, x) - f_value(p, -x)), 0.0, places=90)
        self.assertAlmostEqual(float(gradient_ratio(p, x) + gradient_ratio(p, -x)), 0.0, places=90)


class AdamRecurrenceTests(unittest.TestCase):
    def test_first_step_matches_frozen_closed_form(self):
        p = parameters(10, dps=100)
        state = initial_state(p)
        nxt, record = step(p, state)
        expected = first_step_closed_form(p)
        self.assertAlmostEqual(float(nxt.x - expected), 0.0, places=90)
        self.assertAlmostEqual(float(record.direction - p.M / (p.M + 1)), 0.0, places=90)

    def test_bias_correction_differs_from_uncorrected_mutant_at_t1(self):
        p = parameters(10, dps=100)
        _, record = step(p, initial_state(p))
        mutant = (p.mpf("0.1") * p.M) / (
            p.sqrt(p.mpf("0.001") * p.M * p.M) + 1
        )
        self.assertGreater(abs(record.direction - mutant), p.mpf("0.5"))

    def test_scaled_and_raw_recurrences_agree_for_safe_kappa(self):
        p = parameters(10, dps=100)
        scaled = initial_state(p)
        t, x, m, v = 1, p.a, p.zero, p.zero
        for _ in range(8):
            scaled, _ = step(p, scaled)
            t, x, m, v = raw_step(p, t, x, m, v)
            self.assertEqual(scaled.t, t)
            self.assertAlmostEqual(float(scaled.x - x), 0.0, places=85)
            self.assertAlmostEqual(float(scaled.mu - m / p.M), 0.0, places=85)
            self.assertAlmostEqual(float(scaled.nu - v / (p.M * p.M)), 0.0, places=85)

    def test_state_index_advances_once(self):
        p = parameters(10, dps=80)
        nxt, record = step(p, ScaledState(1, p.a, p.zero, p.zero))
        self.assertEqual(nxt.t, 2)
        self.assertEqual(record.t, 1)


class EvidenceBoundaryTests(unittest.TestCase):
    def test_stationarity_boundary_is_closed(self):
        p = parameters(10, dps=80)
        self.assertTrue(is_stationary(p, p.pi / 4))
        self.assertTrue(is_stationary(p, -p.pi / 4))
        self.assertFalse(is_stationary(p, p.pi / 4 + p.mpf("1e-30")))

    def test_locator_output_is_not_certificate_eligible(self):
        self.assertFalse(certificate_eligible(EVIDENCE_FLOATING_LOCATOR))
        self.assertTrue(certificate_eligible(EVIDENCE_EXACT_ANALYTIC))
        self.assertTrue(certificate_eligible(EVIDENCE_CERTIFIED_INTERVAL))

    def test_one_step_locator_is_labeled_and_matches_recurrence(self):
        p = parameters(10, dps=80)
        result = locate(p, max_calls=1)
        nxt, _ = step(p, initial_state(p))
        self.assertEqual(result["evidence"], EVIDENCE_FLOATING_LOCATOR)
        self.assertFalse(result["certificate_eligible"])
        self.assertEqual(result["calls_simulated"], 1)
        self.assertAlmostEqual(float(result["last_x"] - nxt.x), 0.0, places=70)


if __name__ == "__main__":
    unittest.main()
