from fractions import Fraction
from pathlib import Path
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

from probe_b import balanced_h_min, exact_envelope, orbit_loss
from run_probe_b import main as run_probe_b


class ProbeBTests(unittest.TestCase):
    def test_balanced_h_min_known_valid_and_invalid(self):
        self.assertEqual(balanced_h_min(7, 4), 13)
        self.assertEqual(balanced_h_min(8, 4), 16)
        with self.assertRaises(ValueError):
            balanced_h_min(-1, 4)
        with self.assertRaises(ValueError):
            balanced_h_min(3, 0)

    def test_general_loss_matches_direct_k0_cell(self):
        a = Fraction(3, 25)
        u = Fraction(175, 76)
        v = Fraction(125, 228)
        self.assertEqual(orbit_loss(4, 4, a, u, v, 1), Fraction(263, 1824))
        self.assertEqual(orbit_loss(4, 4, a, u, v, 2), Fraction(263, 1824))

    def test_exact_envelope_replays_a0_and_float_agrees(self):
        result = exact_envelope(4, 4, Fraction(3, 25))
        self.assertEqual(result["value"], Fraction(263, 1824))
        self.assertEqual(result["active_s"], (1, 2))
        self.assertAlmostEqual(float(result["value"]), result["value_float"], places=14)
        self.assertEqual(result["trace"], Fraction(1))

    def test_exact_envelope_matches_independent_all_intersections_check(self):
        for d, n, a in ((4, 5, Fraction(3, 32)), (4, 16, Fraction(1, 128))):
            result = exact_envelope(d, n, a)
            b = 1 - d * a
            lines = []
            for s in range(n + 1):
                h = balanced_h_min(s, d)
                endpoint_a = Fraction(d * h - s * s, d * n * n) / ((d - 1) * a)
                endpoint_b = Fraction(s - d * n * a) ** 2 / (d * n * n * a * b)
                lines.append((endpoint_a - endpoint_b, endpoint_b))
            candidates = {Fraction(0), Fraction(1)}
            for i, (m1, b1) in enumerate(lines):
                for m2, b2 in lines[i + 1 :]:
                    if m1 != m2:
                        x = Fraction(b2 - b1, m1 - m2)
                        if 0 <= x <= 1:
                            candidates.add(x)
            brute = max(min(m * x + intercept for m, intercept in lines) for x in candidates)
            self.assertEqual(result["value"], brute)

    def test_runner_no_write_mode(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "should_not_exist.json"
            code = run_probe_b(["--no-write", "--n-max", "4", "--output", str(output)])
            self.assertEqual(code, 0)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
