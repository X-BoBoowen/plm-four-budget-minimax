"""Independent coordinate-level replay of the DIMTRANS-K0 certificate.

This module intentionally does not import ``exact_family``.  It evaluates
projections from explicit rational vectors rather than reusing the reduced
closed-form orbit identities.
"""

from fractions import Fraction as F


def _candidate_raw(n: int):
    if n < 4:
        raise ValueError("n must be at least four")
    d = 5 * n**3 - 12 * n**2 + 3 * n + 12
    return {
        "a": F(2 * (5 * n + 4), 5 * n**2 * (n + 1)),
        "b": F(5 * n**2 - 5 * n - 8, 5 * n * (n + 1)),
        "x1": F(25 * n**4 - 50 * n**3 - 67 * n**2 + 92 * n + 80, 5 * (n + 1) * d),
        "x2": F((n - 1) * (3 * n + 5) * (5 * n + 4), 5 * (n + 1) * d),
        "u": F(5 * n**3 * (n + 1) * (5 * n + 1), 4 * (5 * n + 4) * d),
        "v": F(25 * n**3 * (n - 3) * (n + 1), 4 * (5 * n + 4) * d),
        "c": F(25 * n**3 - 20 * n**2 - 53 * n - 16, 2 * (5 * n + 4) * d),
    }


def _dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def _projection_norms(n: int, vector):
    light_mean = sum(vector[:n]) / n
    pa = tuple(vector[i] - light_mean for i in range(n)) + (F(0),)
    z = (F(1),) * n + (F(-n),)
    pb_norm2 = _dot(z, vector) ** 2 / _dot(z, z)
    return _dot(pa, pa), pb_norm2


def _mass_mode_eigenvalues(n: int, a: F, b: F):
    p = (a,) * n + (b,)

    def mass_quadratic(vector):
        return sum(p_i * x_i * x_i for p_i, x_i in zip(p, vector)) - _dot(p, vector) ** 2

    y = (F(1), F(-1)) + (F(0),) * (n - 1)
    z = (F(1),) * n + (F(-n),)
    return mass_quadratic(y) / _dot(y, y), mass_quadratic(z) / _dot(z, z)


def _representative_error(n: int, s: int, a: F, b: F):
    counts = (1,) * s + (0,) * (n - s) + (n - s,)
    p = (a,) * n + (b,)
    return tuple(F(k, n) - p_i for k, p_i in zip(counts, p))


def replay_directly(n: int):
    p = _candidate_raw(n)
    a, b, x1, x2 = p["a"], p["b"], p["x1"], p["x2"]
    u, v, c = p["u"], p["v"], p["c"]
    mass_a, mass_b = _mass_mode_eigenvalues(n, a, b)

    losses = []
    norms = {}
    for s in range(n + 1):
        pa2, pb2 = _projection_norms(n, _representative_error(n, s, a, b))
        norms[s] = (pa2, pb2)
        losses.append(u * pa2 + v * pb2)

    primal_a = (x1 * norms[1][0] + x2 * norms[2][0]) / (n - 1)
    primal_b = x1 * norms[1][1] + x2 * norms[2][1]
    trace_residual = u * (n - 1) * mass_a + v * mass_b - 1
    primal_a_residual = primal_a - c * mass_a
    primal_b_residual = primal_b - c * mass_b
    residuals = tuple(loss - c for loss in losses)
    minimum = min(residuals)
    threshold_gap = c - F(1, 2 * n - 1)
    active = tuple(i for i, value in enumerate(residuals) if value == 0)
    all_constraints = (
        F(0) < a < F(1, n)
        and b > 0
        and n * a + b == 1
        and x1 >= 0
        and x2 >= 0
        and x1 + x2 == 1
        and u >= 0
        and v >= 0
        and trace_residual == 0
        and primal_a_residual == 0
        and primal_b_residual == 0
        and minimum >= 0
        and threshold_gap > 0
    )
    return {
        **p,
        "trace_residual": trace_residual,
        "primal_a_residual": primal_a_residual,
        "primal_b_residual": primal_b_residual,
        "minimum_dual_residual": minimum,
        "active_orbits": active,
        "threshold_gap": threshold_gap,
        "all_constraints": all_constraints,
    }
