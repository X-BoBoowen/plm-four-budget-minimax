"""Exact arithmetic for the one frozen DIMTRANS-K0 symmetric family."""

from fractions import Fraction as F


def invariant_mass_eigenvalues(n: int, a: F):
    a = F(a)
    b = 1 - n * a
    return a, (n + 1) * a * b


def a_mode_norm2(n: int, s: int, h: int):
    return F(n * h - s * s, n**3)


def b_mode_norm2(n: int, s: int, a: F):
    a = F(a)
    return F(n + 1, n**3) * (s - n * n * a) ** 2


def orbit_loss(n: int, s: int, a: F, u: F, v: F):
    return F(u) * a_mode_norm2(n, s, s) + F(v) * b_mode_norm2(n, s, a)


def orbit_moment_eigenvalues(n: int, a: F, orbit_totals):
    total = sum(F(w) for w in orbit_totals.values())
    if total != 1:
        raise ValueError("orbit totals must sum to one")
    lam_a = sum(
        F(w) * F(s * (n - s), n**3 * (n - 1))
        for s, w in orbit_totals.items()
    )
    lam_b = sum(F(w) * b_mode_norm2(n, s, a) for s, w in orbit_totals.items())
    return lam_a, lam_b


def candidate_parameters(n: int):
    """Return the unique frozen two-orbit continuation of the A0 certificate."""
    if n < 4:
        raise ValueError("DIMTRANS-K0 is frozen only for n >= 4")
    d = 5 * n**3 - 12 * n**2 + 3 * n + 12
    a = F(2 * (5 * n + 4), 5 * n**2 * (n + 1))
    b = F(5 * n**2 - 5 * n - 8, 5 * n * (n + 1))
    x1 = F(
        25 * n**4 - 50 * n**3 - 67 * n**2 + 92 * n + 80,
        5 * (n + 1) * d,
    )
    x2 = F((n - 1) * (3 * n + 5) * (5 * n + 4), 5 * (n + 1) * d)
    u = F(5 * n**3 * (n + 1) * (5 * n + 1), 4 * (5 * n + 4) * d)
    v = F(25 * n**3 * (n - 3) * (n + 1), 4 * (5 * n + 4) * d)
    c = F(
        25 * n**3 - 20 * n**2 - 53 * n - 16,
        2 * (5 * n + 4) * d,
    )
    return {"a": a, "b": b, "x1": x1, "x2": x2, "u": u, "v": v, "c": c}


def verify_candidate(n: int):
    """Exact finite certificate audit for one n; no floating arithmetic."""
    p = candidate_parameters(n)
    a, b = p["a"], p["b"]
    x1, x2 = p["x1"], p["x2"]
    u, v, c = p["u"], p["v"], p["c"]
    mass_a, mass_b = invariant_mass_eigenvalues(n, a)
    primal_a, primal_b = orbit_moment_eigenvalues(n, a, {1: x1, 2: x2})
    trace_residual = u * (n - 1) * mass_a + v * mass_b - 1
    primal_a_residual = primal_a - c * mass_a
    primal_b_residual = primal_b - c * mass_b
    dual_residuals = tuple(orbit_loss(n, s, a, u, v) - c for s in range(n + 1))
    minimum_dual_residual = min(dual_residuals)
    active_orbits = tuple(s for s, residual in enumerate(dual_residuals) if residual == 0)
    threshold_gap = c - F(1, 2 * n - 1)
    positivity = min(a, b, x1, x2, u, v, c) > 0
    all_constraints = (
        a < F(1, n)
        and n * a + b == 1
        and x1 + x2 == 1
        and positivity
        and trace_residual == 0
        and primal_a_residual == 0
        and primal_b_residual == 0
        and minimum_dual_residual >= 0
        and threshold_gap > 0
    )
    return {
        **p,
        "trace_residual": trace_residual,
        "primal_a_residual": primal_a_residual,
        "primal_b_residual": primal_b_residual,
        "dual_residuals": dual_residuals,
        "minimum_dual_residual": minimum_dual_residual,
        "active_orbits": active_orbits,
        "threshold_gap": threshold_gap,
        "all_constraints": all_constraints,
    }


def floating_diagnostics(n: int):
    """Floating view for diagnostics only; exact signs come from Fractions."""
    report = verify_candidate(n)
    return {
        "a": float(report["a"]),
        "c": float(report["c"]),
        "threshold_gap": float(report["threshold_gap"]),
        "minimum_dual_residual": float(report["minimum_dual_residual"]),
    }
