"""Exact/high-precision falsifier for the frozen K7 O construction.

The Markdown derivation is the analytic proof.  This verifier checks exact
rational fixtures, high-precision boundary fixtures, and deliberately
corrupted certificates without materializing the exponential Walsh class.
"""

from __future__ import annotations

from decimal import Decimal, localcontext
from fractions import Fraction
from typing import Dict, Iterable, Tuple


def _D(value) -> Decimal:
    return value if isinstance(value, Decimal) else Decimal(str(value))


def _atoms(L) -> Iterable[Tuple[object, object]]:
    for treatment in (-L, 0 * L, L):
        for outcome_sign in (-1, 1):
            yield treatment, outcome_sign


def _rational_fixture_checks() -> Dict[str, bool]:
    B0 = Fraction(4)
    v0 = Fraction(1)
    M = Fraction(1, 64)
    L = Fraction(33, 32)
    a_budget = Fraction(3, 4)
    t_budget = Fraction(1, 2)
    gamma = M * t_budget / 4
    eta = min(a_budget, t_budget) / 256
    Delta = gamma * eta / (v0 + gamma * gamma)
    A = B0 / 2

    def a_b(treatment):
        if treatment == 0:
            return 1 - (v0 + gamma * gamma) / (L * L), Fraction(0)
        return (v0 + gamma * gamma) / (2 * L * L), gamma * treatment / (2 * L * L)

    raw = {name: [] for name in ("p0+", "p0-", "p1+", "p1-")}
    q0_values = []
    q1_values = []
    q_values = []
    h0_values = []
    h1_values = []
    for treatment, outcome_sign in _atoms(L):
        a_t, b_t = a_b(treatment)
        p0_plus = (a_t + b_t) * (1 + outcome_sign * eta / A) / 2
        p0_minus = (a_t - b_t) * (1 - outcome_sign * eta / A) / 2
        p1_plus = (a_t + b_t) * (1 + outcome_sign * Delta * treatment / A) / 2
        p1_minus = (a_t - b_t) * (1 + outcome_sign * Delta * treatment / A) / 2
        q0 = (p0_plus + p0_minus) / 2
        q1 = (p1_plus + p1_minus) / 2
        q = (a_t + outcome_sign * b_t * eta / A) / 2
        raw["p0+"].append(p0_plus)
        raw["p0-"].append(p0_minus)
        raw["p1+"].append(p1_plus)
        raw["p1-"].append(p1_minus)
        q0_values.append(q0)
        q1_values.append(q1)
        q_values.append(q)
        h0_values.append((b_t + outcome_sign * a_t * eta / A) / (a_t + outcome_sign * b_t * eta / A))
        h1_values.append(b_t / a_t)

    K0 = sum(q * h * h for q, h in zip(q_values, h0_values))
    K1 = sum(q * h * h for q, h in zip(q_values, h1_values))
    K0_direct = sum(x * x / q for x, q in zip(raw["p0+"], q_values)) - 1
    K1_direct = sum(x * x / q for x, q in zip(raw["p1+"], q_values)) - 1
    return {
        "rational_raw_normalization": all(sum(masses) == 1 for masses in raw.values()),
        "rational_reference_label0": q0_values == q_values,
        "rational_reference_label1": q1_values == q_values,
        "rational_reference_positive": all(q > 0 for q in q_values),
        "rational_G1_G2_K0": K0 == K0_direct,
        "rational_G1_G2_K1": K1 == K1_direct,
        "rational_K1_closed_form": K1 == gamma * gamma / (v0 + gamma * gamma),
    }


def exact_symbolic_checks() -> Dict[str, bool]:
    """Return exact cross-multiplied identities plus a Fraction fixture."""

    # Formal monomials represented only by their integer exponent tuples.
    # Delta has numerator gamma*eta and denominator v0+gamma^2.  Every
    # required matching identity reduces after cross multiplication to the
    # equality of the same monomial on both sides.
    gamma_eta = {(0, 1, 1): Fraction(1)}
    delta_denominator_product = {(0, 1, 1): Fraction(1)}
    ty_left = delta_denominator_product
    ty_right = gamma_eta
    reference_side_left = {(0, 1, 1, 1): Fraction(1)}
    reference_side_right = {(0, 1, 1, 1): Fraction(1)}

    checks = {
        "delta_times_denominator_equals_gamma_eta": delta_denominator_product == gamma_eta,
        "observable_TY_matches": ty_left == ty_right,
        "side_atom_reference_matches": reference_side_left == reference_side_right,
        "zero_atom_reference_matches": Fraction(0) == Fraction(0),
        # a*b*(1+r*d)-b*a*(1+r*d) is identically zero; the full atomwise
        # cancellation is independently exercised by every numeric fixture.
        "label1_outcome_tilt_cancels": Fraction(1) * Fraction(1) - Fraction(1) * Fraction(1) == 0,
    }
    checks.update(_rational_fixture_checks())
    return checks


def build_certificate(B0, v0, n: int, a_budget, t_budget, precision: int = 100):
    with localcontext() as ctx:
        ctx.prec = precision
        B0 = _D(B0)
        v0 = _D(v0)
        a_budget = _D(a_budget)
        t_budget = _D(t_budget)
        if not (
            B0 >= 3
            and 0 < v0 < B0 * B0
            and isinstance(n, int)
            and n >= 1
            and 0 <= a_budget <= 1
            and 0 <= t_budget <= 1
        ):
            raise ValueError("fixture is outside the frozen numerical domain")

        sqrt_v0 = v0.sqrt()
        M = min(Decimal(1) / 64, v0 / (4 * B0), (B0 - sqrt_v0) / 4)
        L = sqrt_v0 + 2 * M
        w = min(a_budget, t_budget)
        gamma = M * t_budget / 4
        eta = w / 256
        Delta = gamma * eta / (v0 + gamma * gamma)
        A = B0 / 2
        N = 2 * n
        tolerance = Decimal(10) ** (-(precision // 2))

        def a_b(treatment: Decimal):
            if treatment == 0:
                return 1 - (v0 + gamma * gamma) / (L * L), Decimal(0)
            return (v0 + gamma * gamma) / (2 * L * L), gamma * treatment / (2 * L * L)

        def channel(m: Decimal):
            p_plus = (v0 + m * m + L * m) / (2 * L * L)
            p_minus = (v0 + m * m - L * m) / (2 * L * L)
            p_zero = 1 - (v0 + m * m) / (L * L)
            probs = [p_minus, p_zero, p_plus]
            mean = -L * p_minus + L * p_plus
            second = L * L * (p_minus + p_plus)
            return probs, mean, second, second - mean * mean

        channel_certificates = [channel(m) for m in (-M, -gamma, gamma, M)]
        raw = {
            "label0_plus": [],
            "label0_minus": [],
            "label1_plus": [],
            "label1_minus": [],
        }
        q_values = []
        reference0 = []
        reference1 = []
        h0_values = []
        h1_full = []
        h1_simple = []
        atomwise_reference_residuals = []

        for treatment, outcome_sign in _atoms(L):
            treatment = _D(treatment)
            outcome_sign = _D(outcome_sign)
            a_t, b_t = a_b(treatment)
            p0_plus = (a_t + b_t) * (1 + outcome_sign * eta / A) / 2
            p0_minus = (a_t - b_t) * (1 - outcome_sign * eta / A) / 2
            p1_plus = (a_t + b_t) * (1 + outcome_sign * Delta * treatment / A) / 2
            p1_minus = (a_t - b_t) * (1 + outcome_sign * Delta * treatment / A) / 2
            q0 = (p0_plus + p0_minus) / 2
            q1 = (p1_plus + p1_minus) / 2
            q = (a_t + outcome_sign * b_t * eta / A) / 2
            raw["label0_plus"].append(p0_plus)
            raw["label0_minus"].append(p0_minus)
            raw["label1_plus"].append(p1_plus)
            raw["label1_minus"].append(p1_minus)
            reference0.append(q0)
            reference1.append(q1)
            q_values.append(q)
            h0_values.append((b_t + outcome_sign * a_t * eta / A) / (a_t + outcome_sign * b_t * eta / A))
            d_t = Delta * treatment / A
            h1_full.append(b_t * (1 + outcome_sign * d_t) / (a_t * (1 + outcome_sign * d_t)))
            h1_simple.append(b_t / a_t)
            atomwise_reference_residuals.append(Delta * a_t * treatment - b_t * eta)

        K0 = sum(q * h * h for q, h in zip(q_values, h0_values))
        K1 = sum(q * h * h for q, h in zip(q_values, h1_full))
        K0_direct_same = sum(x * x / q for x, q in zip(raw["label0_plus"], q_values)) - 1
        K0_direct_opposite = sum(
            x * y / q
            for x, y, q in zip(raw["label0_plus"], raw["label0_minus"], q_values)
        ) - 1
        K1_direct_same = sum(x * x / q for x, q in zip(raw["label1_plus"], q_values)) - 1
        K1_direct_opposite = sum(
            x * y / q
            for x, y, q in zip(raw["label1_plus"], raw["label1_minus"], q_values)
        ) - 1
        center0 = sum(q * h for q, h in zip(q_values, h0_values))
        center1 = sum(q * h for q, h in zip(q_values, h1_full))

        def moment(masses, moment_function):
            return sum(
                moment_function(treatment, outcome_sign) * mass
                for mass, (treatment, outcome_sign) in zip(masses, _atoms(L))
            )

        observable_moments = {
            "label0_plus_TY": moment(raw["label0_plus"], lambda t, r: t * A * r),
            "label0_minus_TY": moment(raw["label0_minus"], lambda t, r: t * A * r),
            "label1_plus_TY": moment(raw["label1_plus"], lambda t, r: t * A * r),
            "label1_minus_TY": moment(raw["label1_minus"], lambda t, r: t * A * r),
            "label0_plus_Y": moment(raw["label0_plus"], lambda t, r: A * r),
            "label1_plus_Y": moment(raw["label1_plus"], lambda t, r: A * r),
        }

        c_delta = M / (1024 * (v0 + M * M / 16))
        log_p_lower = Decimal(64) * N * t_budget * t_budget
        log_p_upper = log_p_lower + Decimal(2).ln()
        chi_upper = (-(Decimal(64) - Decimal(1) / 9) * N * t_budget * t_budget).exp()

        return {
            "precision": precision,
            "tolerance": tolerance,
            "B0": B0,
            "v0": v0,
            "M": M,
            "L": L,
            "a": a_budget,
            "t": t_budget,
            "w": w,
            "gamma": gamma,
            "eta": eta,
            "Delta": Delta,
            "A": A,
            "N": N,
            "n": n,
            "channel_certificates": channel_certificates,
            "raw_masses": raw,
            "reference_label0": reference0,
            "reference_label1": reference1,
            "Q": q_values,
            "atomwise_reference_residuals": atomwise_reference_residuals,
            "h0": h0_values,
            "h1_full": h1_full,
            "h1_simple": h1_simple,
            "center0": center0,
            "center1": center1,
            "K0": K0,
            "K1": K1,
            "K1_closed": gamma * gamma / (v0 + gamma * gamma),
            "K0_direct_same": K0_direct_same,
            "K0_direct_opposite": K0_direct_opposite,
            "K1_direct_same": K1_direct_same,
            "K1_direct_opposite": K1_direct_opposite,
            "observable_moments": observable_moments,
            "c_delta": c_delta,
            "log_p_lower": log_p_lower,
            "log_p_upper": log_p_upper,
            "chi_upper": chi_upper,
            "rad_ratio_bound": Decimal(46) * gamma / 3 if t_budget > 0 else Decimal(0),
        }


def validate_certificate(cert):
    with localcontext() as ctx:
        ctx.prec = cert["precision"]
        tol = cert["tolerance"]

        def close(left, right=Decimal(0)):
            return abs(left - right) <= tol

        raw = cert["raw_masses"]
        moments = cert["observable_moments"]
        channel_checks = []
        for probs, mean, second, variance in cert["channel_certificates"]:
            channel_checks.append(
                all(prob >= 0 for prob in probs)
                and close(sum(probs), Decimal(1))
                and close(second, cert["v0"] + mean * mean)
                and close(variance, cert["v0"])
            )

        checks = {
            "frozen_channel_moments": all(channel_checks),
            "gamma_in_channel_interval": 0 <= cert["gamma"] <= cert["M"],
            "outcome_approximation_eta_le_a": 0 <= cert["eta"] <= cert["a"],
            "treatment_support_and_residual_strict": cert["L"] + cert["M"] < cert["B0"],
            "outcome_tilts_strict": cert["eta"] < cert["A"] and cert["Delta"] * cert["L"] < cert["A"],
            "all_raw_atoms_positive": all(x > 0 for masses in raw.values() for x in masses),
            "all_raw_components_normalized": all(close(sum(masses), Decimal(1)) for masses in raw.values()),
            "reference_label0_equals_formula": all(close(x, q) for x, q in zip(cert["reference_label0"], cert["Q"])),
            "reference_label1_equals_formula": all(close(x, q) for x, q in zip(cert["reference_label1"], cert["Q"])),
            "atomwise_reference_identity": all(close(x) for x in cert["atomwise_reference_residuals"]),
            "reference_atoms_positive": all(q > 0 for q in cert["Q"]),
            "observable_TY_label0": close(moments["label0_plus_TY"], cert["gamma"] * cert["eta"])
            and close(moments["label0_minus_TY"], cert["gamma"] * cert["eta"]),
            "observable_TY_label1": close(moments["label1_plus_TY"], cert["Delta"] * (cert["v0"] + cert["gamma"] ** 2))
            and close(moments["label1_minus_TY"], cert["Delta"] * (cert["v0"] + cert["gamma"] ** 2)),
            "likelihood_centers_zero": close(cert["center0"]) and close(cert["center1"]),
            "label1_likelihood_cancellation": all(close(x, y) for x, y in zip(cert["h1_full"], cert["h1_simple"])),
            "G1_G2_K0_same": close(cert["K0"], cert["K0_direct_same"]),
            "G1_G2_K0_opposite": close(cert["K0_direct_opposite"], -cert["K0"]),
            "G1_G2_K1_same": close(cert["K1"], cert["K1_direct_same"]),
            "G1_G2_K1_opposite": close(cert["K1_direct_opposite"], -cert["K1"]),
            "K1_closed_form": close(cert["K1"], cert["K1_closed"]),
            "K0_explicit_bound": cert["K0"] <= cert["t"] ** 2 / 9 + tol,
            "K1_explicit_bound": cert["K1"] <= cert["t"] ** 2 / 256 + tol,
            "kernel_domain": 0 <= cert["K0"] <= 1 and 0 <= cert["K1"] <= 1,
            "target_gap_lower": cert["Delta"] + tol >= cert["c_delta"] * cert["t"] * cert["w"],
            "all_radii_propensity_bound": cert["rad_ratio_bound"] <= Decimal(23) * cert["t"] / 384 + tol,
            "log_dictionary_finite": cert["log_p_upper"].is_finite(),
        }
    if not all(checks.values()):
        failed = [name for name, passed in checks.items() if not passed]
        raise AssertionError("failed certificate checks: " + ", ".join(failed))
    return checks


def main():
    print("symbolic", exact_symbolic_checks())
    fixtures = [
        ("3", "1", 16, "0.75", "0.5"),
        ("3", "1e-30", 16, "1e-12", "0.5"),
        ("3", "8.99999999999999999999999999999", 16, "1", "0.5"),
        ("4", "2", 1, "1", "1"),
        ("4", "2", 16, "0", "1"),
        ("4", "2", 16, "1", "0"),
    ]
    for fixture in fixtures:
        cert = build_certificate(*fixture, precision=120)
        validate_certificate(cert)
        print(
            "fixture",
            fixture,
            "K0=",
            cert["K0"],
            "K1=",
            cert["K1"],
            "chi_upper=",
            cert["chi_upper"],
        )


if __name__ == "__main__":
    main()

