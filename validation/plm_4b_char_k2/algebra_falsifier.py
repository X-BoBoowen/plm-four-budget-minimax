"""Exact transcription helper for the frozen K2 algebraic gate."""

from fractions import Fraction as F
from itertools import product


def envelope_terms(a: F, s: F, b: F, t: F) -> dict[str, F]:
    values = (a, s, b, t)
    if any(x < 0 or x > 1 for x in values):
        raise ValueError("budgets must lie in [0,1]")

    A = a + s * s
    B = b + t * t
    M = min(s, t) ** 2
    D = (a + s) * (b + t)
    T_mu = a * (b + t) + (a + s) ** 2
    T_pi = b * (a + s) + (b + t) ** 2
    x_star = A * B + M + t * min(a, t) + s * min(b, s)
    v_upper = min(A, D, T_mu, T_pi)
    return {
        "A": A,
        "B": B,
        "M": M,
        "D": D,
        "T_mu": T_mu,
        "T_pi": T_pi,
        "x_star": x_star,
        "v_upper": v_upper,
    }


def scan_rational_grid(denominator: int) -> dict[str, object]:
    if denominator < 1:
        raise ValueError("denominator must be positive")
    grid = [F(k, denominator) for k in range(denominator + 1)]
    minimum = None
    maximum = None
    min_point = None
    max_point = None
    positive_points = 0
    for point in product(grid, repeat=4):
        terms = envelope_terms(*point)
        x_star = terms["x_star"]
        v_upper = terms["v_upper"]
        if x_star == 0:
            if v_upper != 0:
                raise AssertionError((point, terms))
            continue
        ratio = v_upper / x_star
        positive_points += 1
        if minimum is None or ratio < minimum:
            minimum, min_point = ratio, point
        if maximum is None or ratio > maximum:
            maximum, max_point = ratio, point
    return {
        "positive_points": positive_points,
        "min_v_over_x": minimum,
        "min_point": min_point,
        "max_v_over_x": maximum,
        "max_point": max_point,
    }


if __name__ == "__main__":
    for denominator in (4, 8, 16, 32):
        print(denominator, scan_rational_grid(denominator))

