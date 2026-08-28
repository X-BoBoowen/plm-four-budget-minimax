"""Exact/high-precision falsifier for the frozen K6 construction.

The analytic Markdown proof controls theorem claims.  This module deliberately
does not materialize the exponentially large Walsh dictionary and does not
turn finite fixtures into a proof.
"""

from __future__ import annotations

from decimal import Decimal, localcontext
from fractions import Fraction
from typing import Dict, Iterable, Tuple


Monomial = Tuple[int, int, int]
Polynomial = Dict[Monomial, Fraction]


def _poly_add(*polys: Polynomial) -> Polynomial:
    out: Polynomial = {}
    for poly in polys:
        for monomial, coefficient in poly.items():
            out[monomial] = out.get(monomial, Fraction(0)) + coefficient
            if out[monomial] == 0:
                del out[monomial]
    return out


def _poly_scale(poly: Polynomial, scalar: Fraction) -> Polynomial:
    return {
        monomial: scalar * coefficient
        for monomial, coefficient in poly.items()
        if scalar * coefficient
    }


def _poly_mul(left: Polynomial, right: Polynomial) -> Polynomial:
    out: Polynomial = {}
    for (v1, e1, g1), c1 in left.items():
        for (v2, e2, g2), c2 in right.items():
            monomial = (v1 + v2, e1 + e2, g1 + g2)
            out[monomial] = out.get(monomial, Fraction(0)) + c1 * c2
            if out[monomial] == 0:
                del out[monomial]
    return out


def exact_symbolic_checks() -> Dict[str, bool]:
    """Check the defining identities in an exact Laurent-polynomial ring."""

    v: Polynomial = {(1, 0, 0): Fraction(1)}
    eta: Polynomial = {(0, 1, 0): Fraction(1)}
    gamma: Polynomial = {(0, 0, 1): Fraction(1)}
    one: Polynomial = {(0, 0, 0): Fraction(1)}
    v_inv: Polynomial = {(-1, 0, 0): Fraction(1)}
    delta = _poly_scale(_poly_mul(_poly_mul(eta, gamma), v_inv), Fraction(2))
    kappa = _poly_add(gamma, _poly_mul(delta, eta))

    delta_v = _poly_mul(delta, v)
    two_eta_gamma = _poly_scale(_poly_mul(eta, gamma), Fraction(2))
    marginal = _poly_add(
        _poly_scale(_poly_mul(delta, eta), Fraction(-1)),
        kappa,
        _poly_scale(gamma, Fraction(-1)),
    )
    ty_identity = _poly_add(
        _poly_mul(delta, _poly_add(v, _poly_mul(eta, eta))),
        _poly_scale(_poly_mul(eta, kappa), Fraction(-1)),
        _poly_scale(_poly_mul(eta, gamma), Fraction(-1)),
    )
    reference_identity = _poly_add(
        _poly_mul(delta, _poly_add(v, _poly_mul(eta, eta))),
        _poly_scale(_poly_mul(eta, _poly_add(kappa, gamma)), Fraction(-1)),
    )
    return {
        "delta_v0_equals_2_eta_gamma": _poly_add(
            delta_v, _poly_scale(two_eta_gamma, Fraction(-1))
        )
        == {},
        "outcome_marginal_matches": marginal == {},
        "ty_moment_matches": ty_identity == {},
        "common_reference_matches": reference_identity == {},
        "polynomial_unit_is_nonzero": one != {},
    }


def _D(value) -> Decimal:
    return value if isinstance(value, Decimal) else Decimal(str(value))


def _atoms(L: Decimal) -> Iterable[Tuple[Decimal, Decimal]]:
    for t in (-L, Decimal(0), L):
        for r in (Decimal(-1), Decimal(1)):
            yield t, r


def build_certificate(B0, v0, n: int, s, b, precision: int = 80):
    with localcontext() as ctx:
        ctx.prec = precision
        B0 = _D(B0)
        v0 = _D(v0)
        s = _D(s)
        b = _D(b)
        if not (B0 >= 3 and 0 < v0 < B0 * B0 and n >= 1 and 0 <= s <= 1 and 0 <= b <= 1):
            raise ValueError("fixture is outside the frozen numerical domain")

        sqrt_v0 = v0.sqrt()
        M = min(Decimal(1) / 64, v0 / (4 * B0), (B0 - sqrt_v0) / 4)
        L = sqrt_v0 + 2 * M
        w = min(b, s)
        eta = M * w / 4
        gamma = s / 256
        Delta = 2 * eta * gamma / v0
        kappa = gamma + Delta * eta
        A = B0 / 2
        N = 2 * n
        tolerance = Decimal(10) ** (-(precision // 2))

        def a_b(t: Decimal):
            if t == 0:
                return 1 - (v0 + eta * eta) / (L * L), Decimal(0)
            return (v0 + eta * eta) / (2 * L * L), eta * t / (2 * L * L)

        raw = {
            "label0_plus": [],
            "label0_minus": [],
            "label1_plus": [],
            "label1_minus": [],
        }
        q_values = []
        h0_values = []
        h1_values = []
        reference0 = []
        reference1 = []

        for t, r in _atoms(L):
            a_t, b_t = a_b(t)
            p0_plus = (a_t + b_t) * (1 + r * gamma / A) / 2
            p0_minus = (a_t - b_t) * (1 - r * gamma / A) / 2
            p1_plus = (a_t - b_t) * (1 + r * (Delta * t + kappa) / A) / 2
            p1_minus = (a_t + b_t) * (1 + r * (Delta * t - kappa) / A) / 2
            q0 = (p0_plus + p0_minus) / 2
            q1 = (p1_plus + p1_minus) / 2
            q = (a_t + r * b_t * gamma / A) / 2
            raw["label0_plus"].append(p0_plus)
            raw["label0_minus"].append(p0_minus)
            raw["label1_plus"].append(p1_plus)
            raw["label1_minus"].append(p1_minus)
            reference0.append(q0)
            reference1.append(q1)
            q_values.append(q)
            h0_values.append((b_t + r * a_t * gamma / A) / (a_t + r * b_t * gamma / A))
            h1_values.append(
                (r * a_t * kappa / A - b_t * (1 + r * Delta * t / A))
                / (a_t + r * b_t * gamma / A)
            )

        K0 = sum(q * h * h for q, h in zip(q_values, h0_values))
        K1 = sum(q * h * h for q, h in zip(q_values, h1_values))
        K0_direct = sum(x * x / q for x, q in zip(raw["label0_plus"], q_values)) - 1
        K1_direct = sum(x * x / q for x, q in zip(raw["label1_plus"], q_values)) - 1
        center0 = sum(q * h for q, h in zip(q_values, h0_values))
        center1 = sum(q * h for q, h in zip(q_values, h1_values))

        log_p_lower = Decimal(64) * N * s * s
        log_p_upper = log_p_lower + Decimal(2).ln()
        exponent = -(Decimal(64) - Decimal(1) / 196) * N * s * s
        chi_upper = exponent.exp()

        return {
            "precision": precision,
            "B0": B0,
            "v0": v0,
            "M": M,
            "L": L,
            "w": w,
            "eta": eta,
            "gamma": gamma,
            "Delta": Delta,
            "kappa": kappa,
            "A": A,
            "N": N,
            "n": n,
            "s": s,
            "b": b,
            "tolerance": tolerance,
            "raw_masses": raw,
            "reference_label0": reference0,
            "reference_label1": reference1,
            "Q": q_values,
            "h0": h0_values,
            "h1": h1_values,
            "center0": center0,
            "center1": center1,
            "K0": K0,
            "K1": K1,
            "K0_direct": K0_direct,
            "K1_direct": K1_direct,
            "log_p_lower": log_p_lower,
            "log_p_upper": log_p_upper,
            "chi_upper": chi_upper,
        }


def validate_certificate(cert):
    with localcontext() as ctx:
        ctx.prec = cert["precision"]
        tol = cert["tolerance"]

        def close(left, right=Decimal(0)):
            return abs(left - right) <= tol

        raw = cert["raw_masses"]
        checks = {
            "eta_in_frozen_interval": 0 <= cert["eta"] <= cert["M"],
            "treatment_support_strict": cert["L"] + cert["M"] < cert["B0"],
            "all_raw_atoms_nonnegative": all(x >= 0 for masses in raw.values() for x in masses),
            "all_raw_components_normalized": all(close(sum(masses), Decimal(1)) for masses in raw.values()),
            "reference_label0_equals_formula": all(
                close(x, q) for x, q in zip(cert["reference_label0"], cert["Q"])
            ),
            "reference_label1_equals_formula": all(
                close(x, q) for x, q in zip(cert["reference_label1"], cert["Q"])
            ),
            "reference_atoms_positive": all(q > 0 for q in cert["Q"]),
            "likelihood_centers_zero": close(cert["center0"]) and close(cert["center1"]),
            "G1_G2_K0_agree": close(cert["K0"], cert["K0_direct"]),
            "G1_G2_K1_agree": close(cert["K1"], cert["K1_direct"]),
            "K0_bound": cert["K0"] <= cert["s"] * cert["s"] / 225 + tol,
            "K1_bound": cert["K1"] <= cert["s"] * cert["s"] / 196 + tol,
            "target_gap_nonnegative": cert["Delta"] >= 0,
            "outcome_mean_envelope": cert["Delta"] * cert["L"] + cert["kappa"] < cert["A"],
            "log_dictionary_finite": cert["log_p_upper"].is_finite(),
        }
    if not all(checks.values()):
        failed = [name for name, passed in checks.items() if not passed]
        raise AssertionError("failed certificate checks: " + ", ".join(failed))
    return checks


def main():
    symbolic = exact_symbolic_checks()
    fixtures = [
        (3, 1, 16, Decimal("0.5"), 1),
        (3, Decimal("1e-8"), 16, Decimal("0.5"), Decimal("1e-6")),
        (3, Decimal("8.999999"), 16, Decimal("0.5"), 1),
        (4, 2, 1, 1, 1),
        (4, 2, 16, 0, 1),
        (4, 2, 16, Decimal("0.5"), 0),
    ]
    print("symbolic", symbolic)
    for fixture in fixtures:
        cert = build_certificate(*fixture, precision=100)
        validate_certificate(cert)
        print(
            "fixture",
            fixture,
            "K0=", cert["K0"],
            "K1=", cert["K1"],
            "chi_upper=", cert["chi_upper"],
        )


if __name__ == "__main__":
    main()
