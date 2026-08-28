"""Exact deterministic checks for the K2 proof audit.

These helpers encode algebraic identities and finite falsifier grids only.  They
do not claim to prove the continuous empirical-process statements recorded in
the accompanying proof certificates.
"""

from fractions import Fraction as F


def _expectation(probs, values):
    return sum((p * v for p, v in zip(probs, values)), F(0))


def joint_squared_norm(probs, pi, u, gamma, f):
    values = [gamma * (p + noise) + fx for p, noise, fx in zip(pi, u, f)]
    return _expectation(probs, [value * value for value in values])


def curvature_lower_bound(probs, f, gamma, variance_lower, pi_bound):
    f_norm_sq = _expectation(probs, [fx * fx for fx in f])
    return variance_lower * (gamma * gamma + f_norm_sq) / (
        2 * (1 + pi_bound) * (1 + pi_bound)
    )


def old_population_h_bound(r, wz):
    del wz
    return r * r


def corrected_population_h_bound(r, wz):
    return r * r + wz * wz


def objective_norm_upper(d, r, wz, ell):
    if r <= 0:
        raise ValueError("the frozen radius floor makes r strictly positive")
    return d + d * wz / r + ell


def final_o_source_terms():
    return {
        "a*d",
        "x^2",
        "r^2",
        "lambda*d^2",
        "tau",
        "ell*(a+r)",
        "(1+a+d+x+r)*wz",
        "(a*d/r)*wz",
        "wz^2",
        "(d/r)*wz^2",
        "wz^3",
        "ell*wz",
    }


def _ratios(terms, target):
    if target <= 0:
        raise ValueError("the expectation target must be positive")
    return {name: value / target for name, value in terms.items()}


def o_absorption_ratios(a, x, y, s, h, q, n_minus_six):
    if x > y or x < a + s:
        raise ValueError("not an O safe-branch budget cell")
    r = max(s, h)
    rho = n_minus_six
    d = y + r + rho
    ell = d * n_minus_six / r
    target = q + a * y + x * x
    terms = {
        "a*d": a * d,
        "r^2": r * r,
        "lambda*d^2": r * r,
        "ell*(a+r)": ell * (a + r),
        "coefficient*wz": (1 + a + d + x + r) * q,
        "(a*d/r)*wz": a * d * q / r,
        "(1+d/r)*wz^2": (1 + d / r) * q * q,
        "wz^3": q ** 3,
        "ell*wz": ell * q,
    }
    return _ratios(terms, target)


def r_absorption_ratios(b, x, y, t, h, q, n_minus_six):
    if y >= x or y < b + t:
        raise ValueError("not an R safe-branch budget cell")
    r = max(t, h)
    rho = n_minus_six
    d = x + y + r + rho
    ell = d * n_minus_six / r
    target = q + b * x + y * y
    terms = {
        "b*d": b * d,
        "r^2": r * r,
        "lambda*d^2": r * r,
        "ell*(b+r)": ell * (b + r),
        "coefficient*wz": (1 + b + d + y + r) * q,
        "(b*d/r)*wz": b * d * q / r,
        "(1+d/r)*wz^2": (1 + d / r) * q * q,
        "wz^3": q ** 3,
        "ell*wz": ell * q,
    }
    return _ratios(terms, target)


def certified_z_window_nonempty(n, concentration_fraction):
    return concentration_fraction * n >= 1
