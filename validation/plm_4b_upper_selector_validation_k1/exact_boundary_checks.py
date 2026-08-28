"""Exact finite falsifiers for selector-validation K1.

These checks are diagnostics, not proofs.  Continuous claims are proved in
the K1 theory certificates.
"""

from fractions import Fraction as F
from itertools import product
from math import exp, sqrt


def cap_checks():
    checked = 0
    branches = {"active": 0, "inactive": 0, "equality": 0}
    for bpi in (F(1), F(3), F(8), F(17, 3)):
        for r_num in range(1, 9):
            r = bpi * F(r_num, 64)  # r <= bpi/8
            for y, rho in product((F(0), F(1, 64), F(1, 8), F(1)), repeat=2):
                second = 8 * (y + r + rho)
                d = min(bpi, second)
                lam = (r / d) ** 2
                assert d >= 8 * r
                assert F(0) < lam <= F(1, 64) < F(1, 16)
                if bpi < second:
                    branches["active"] += 1
                elif bpi > second:
                    branches["inactive"] += 1
                else:
                    branches["equality"] += 1
                checked += 1
    assert all(branches.values())
    return checked, branches


def selector_and_fallback_checks():
    grid = (F(0), F(1, 16), F(1, 8), F(1, 4), F(1, 2), F(1))
    selector_checked = 0
    fallback_checked = 0
    for a, s, b, t in product(grid, repeat=4):
        x, y = a + s, b + t
        A, B = a + s * s, b + t * t
        M = min(s, t) ** 2
        O = t * min(a, t)
        P = s * min(b, s)
        X = A * B + M + O + P
        T_mu = a * y + x * x
        T_pi = b * x + y * y
        selected = T_mu if x <= y else T_pi
        assert selected <= 48 * X
        selector_checked += 1

        for delta in (F(1, 16), F(1, 8), F(1, 4)):
            if x <= y and s > delta:
                assert X > delta * delta / 4
                fallback_checked += 1
            if y < x and t > delta:
                assert X > delta * delta / 4
                fallback_checked += 1
    return selector_checked, fallback_checked


def clipping_checks():
    checked = 0
    for beta in (F(-3), F(-2), F(0), F(5, 2), F(3)):
        for raw in (F(-100), F(-3), F(-1), F(0), F(3), F(100)):
            clipped = min(F(3), max(F(-3), raw))
            assert abs(clipped - beta) <= abs(raw - beta)
            checked += 1
    return checked


def zero_treatment_probability_diagnostic():
    # Extremal law: |T|=B0 on a p fraction and T=0 otherwise, so E T^2=p B0^2.
    checked = 0
    worst_ratio = 0.0
    for p in (1 / 64, 1 / 8, 1 / 2, 1.0):
        for n in (1, 2, 15, 16, 64):
            lhs = (1.0 - p) ** n
            rhs = exp(-p * n)
            assert lhs <= rhs + 1e-15
            ratio = 3.0 * rhs * sqrt(n)
            worst_ratio = max(worst_ratio, ratio)
            checked += 1
    return checked, worst_ratio


def old_zero_budget_counterexample():
    # B0=4, v_-=v_+=1, singleton public classes, beta=1, T=Y=+-1.
    B0, v, beta = F(4), F(1), F(1)
    assert F(0) < v < B0 * B0
    assert abs(beta) <= 3
    assert abs(F(1)) <= B0
    X = F(0)
    fallback_risk = abs(beta)
    assert X == 0 and fallback_risk == 1
    return 1


if __name__ == "__main__":
    cap_n, cap_branches = cap_checks()
    selector_n, fallback_n = selector_and_fallback_checks()
    clip_n = clipping_checks()
    zero_n, worst_zero = zero_treatment_probability_diagnostic()
    old_n = old_zero_budget_counterexample()
    print(f"cap={cap_n} branches={cap_branches}")
    print(f"selector={selector_n} fallback={fallback_n}")
    print(f"clipping={clip_n}")
    print(f"zero_treatment={zero_n} worst_scaled_exp={worst_zero:.12f}")
    print(f"old_counterexample={old_n}")
    print("failures=0")
