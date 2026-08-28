"""Exact rational checker for the frozen PLM-4B-AB-NATIVE-K9 family.

The checker supplies falsification-oriented arithmetic only.  The analytic
proof and quantifier arguments live in the theory certificates.
"""

from __future__ import annotations

from fractions import Fraction
import json
import math
from typing import Dict, Iterable, Tuple


def _fraction(value) -> Fraction:
    return value if isinstance(value, Fraction) else Fraction(value)


def _rational_sqrt(value: Fraction) -> Fraction:
    value = _fraction(value)
    numerator = math.isqrt(value.numerator)
    denominator = math.isqrt(value.denominator)
    if numerator * numerator != value.numerator or denominator * denominator != value.denominator:
        raise ValueError("v0 must be a rational square in exact fixtures")
    return Fraction(numerator, denominator)


def make_rational_fixture(
    *, B0, v0, a, b, n: int, delta_override=None, kappa_override=None
) -> Dict[str, Fraction]:
    B0 = _fraction(B0)
    v0 = _fraction(v0)
    a = _fraction(a)
    b = _fraction(b)
    root = _rational_sqrt(v0)
    if not (B0 >= 3 and 0 < v0 < B0 * B0 and n >= 1):
        raise ValueError("fixture must be strict-interior with B0>=3 and n>=1")
    m_rho = min(Fraction(1, 64), v0 / (4 * B0), (B0 - root) / 4)
    L = root + 2 * m_rho
    eta = m_rho * b / 4
    gamma = a / 512
    Delta = 2 * eta * gamma / v0 if delta_override is None else _fraction(delta_override)
    kappa = gamma + Delta * eta if kappa_override is None else _fraction(kappa_override)
    return {
        "B0": B0,
        "v0": v0,
        "a": a,
        "b": b,
        "n": Fraction(n),
        "N": Fraction(2 * n),
        "A": B0 / 2,
        "m_rho": m_rho,
        "L": L,
        "eta": eta,
        "gamma": gamma,
        "Delta": Delta,
        "kappa": kappa,
    }


def treatment_probabilities(fx: Dict[str, Fraction], m: Fraction) -> Dict[int, Fraction]:
    v0, L, m = fx["v0"], fx["L"], _fraction(m)
    return {
        1: (v0 + m * m + L * m) / (2 * L * L),
        -1: (v0 + m * m - L * m) / (2 * L * L),
        0: 1 - (v0 + m * m) / (L * L),
    }


def treatment_moments(fx: Dict[str, Fraction], m: Fraction) -> Dict[str, Fraction]:
    probs = treatment_probabilities(fx, m)
    L = fx["L"]
    total = sum(probs.values(), Fraction(0))
    mean = L * (probs[1] - probs[-1])
    second = L * L * (probs[1] + probs[-1])
    return {"total": total, "mean": mean, "second": second, "variance": second - mean * mean}


def _label_parameters(fx: Dict[str, Fraction], label: int, z: int) -> Tuple[Fraction, Fraction, Fraction]:
    if label == 0:
        return Fraction(0), z * fx["eta"], z * fx["gamma"]
    if label == 1:
        return fx["Delta"], -z * fx["eta"], z * fx["kappa"]
    raise ValueError("label must be 0 or 1")


def _tau(fx: Dict[str, Fraction], tau_sign: int) -> Fraction:
    if tau_sign not in (-1, 0, 1):
        raise ValueError("tau_sign must be -1, 0, or 1")
    return tau_sign * fx["L"]


def raw_mass(
    fx: Dict[str, Fraction], label: int, z: int, tau_sign: int, r: int
) -> Fraction:
    if z not in (-1, 1) or r not in (-1, 1):
        raise ValueError("z and r must be signs")
    beta, propensity, mu = _label_parameters(fx, label, z)
    probs = treatment_probabilities(fx, propensity)
    tau = _tau(fx, tau_sign)
    outcome = Fraction(1, 2) * (1 + r * (beta * tau + mu) / fx["A"])
    return probs[tau_sign] * outcome


def alpha_xi(fx: Dict[str, Fraction], tau_sign: int) -> Tuple[Fraction, Fraction]:
    plus = treatment_probabilities(fx, fx["eta"])[tau_sign]
    minus = treatment_probabilities(fx, -fx["eta"])[tau_sign]
    return (plus + minus) / 2, (plus - minus) / 2


def common_reference(fx: Dict[str, Fraction], tau_sign: int, r: int) -> Fraction:
    alpha, xi = alpha_xi(fx, tau_sign)
    return Fraction(1, 2) * (alpha + r * xi * fx["gamma"] / fx["A"])


def moment_matching(fx: Dict[str, Fraction]) -> Dict[str, Fraction]:
    out: Dict[str, Fraction] = {}
    for label in (0, 1):
        ey = Fraction(0)
        ety = Fraction(0)
        for tau_sign in (-1, 0, 1):
            tau = _tau(fx, tau_sign)
            for r in (-1, 1):
                mass = raw_mass(fx, label, 1, tau_sign, r)
                y = fx["A"] * r
                ey += mass * y
                ety += mass * tau * y
        out[f"EY{label}"] = ey
        out[f"ETY{label}"] = ety
    return out


def likelihood_coefficient(
    fx: Dict[str, Fraction], label: int, tau_sign: int, r: int
) -> Fraction:
    alpha, xi = alpha_xi(fx, tau_sign)
    c = fx["gamma"] / fx["A"]
    denominator = alpha + r * xi * c
    if label == 0:
        numerator = xi + r * alpha * c
    elif label == 1:
        k = fx["kappa"] / fx["A"]
        d_tau = fx["Delta"] * _tau(fx, tau_sign) / fx["A"]
        numerator = r * alpha * k - xi * (1 + r * d_tau)
    else:
        raise ValueError("label must be 0 or 1")
    return numerator / denominator


def likelihood_center(fx: Dict[str, Fraction], label: int) -> Fraction:
    return sum(
        common_reference(fx, tau_sign, r)
        * likelihood_coefficient(fx, label, tau_sign, r)
        for tau_sign in (-1, 0, 1)
        for r in (-1, 1)
    )


def likelihood_energy(fx: Dict[str, Fraction], label: int) -> Fraction:
    return sum(
        common_reference(fx, tau_sign, r)
        * likelihood_coefficient(fx, label, tau_sign, r) ** 2
        for tau_sign in (-1, 0, 1)
        for r in (-1, 1)
    )


def direct_raw_gram(
    fx: Dict[str, Fraction], label: int, *, same_coordinate: bool, sign_product: int
) -> Fraction:
    """Compute the Gram entry from raw sign masses, without h-coefficients."""
    if not same_coordinate:
        return Fraction(0)
    if sign_product not in (-1, 1):
        raise ValueError("sign_product must be -1 or 1")
    raw_energy = Fraction(0)
    for tau_sign in (-1, 0, 1):
        for r in (-1, 1):
            difference = raw_mass(fx, label, 1, tau_sign, r) - raw_mass(
                fx, label, -1, tau_sign, r
            )
            q = common_reference(fx, tau_sign, r)
            raw_energy += difference * difference / (4 * q)
    return sign_product * raw_energy


def log_mixture_chi_square_upper(fx: Dict[str, Fraction], label: int) -> Fraction:
    """Return the exponent in chi^2 <= exp(N*K-64*N*S)."""
    S = fx["a"] ** 2 + fx["b"] ** 2
    return fx["N"] * likelihood_energy(fx, label) - 64 * fx["N"] * S


def audit_public_interface(g_mu: Iterable[str], g_pi: Iterable[str]) -> bool:
    return tuple(g_mu) == ("0",) and tuple(g_pi) == ("0",)


def closure_branch(*, n: int, a, b) -> str:
    a, b = _fraction(a), _fraction(b)
    if a * b == 0:
        return "trivial_ab_zero"
    if n < 16:
        return "native_q_small_n"
    S = a * a + b * b
    if float(S) < n ** -0.5:
        return "native_q_small_budget"
    return "nonparametric"


def audit_fixture(fx: Dict[str, Fraction]) -> Dict[str, bool]:
    eta = fx["eta"]
    channel = True
    equal_variance = True
    for m in (eta, -eta):
        probs = treatment_probabilities(fx, m)
        moments = treatment_moments(fx, m)
        channel &= sum(probs.values(), Fraction(0)) == 1 and min(probs.values()) > 0
        equal_variance &= moments["mean"] == m and moments["variance"] == fx["v0"]

    common = True
    atomwise = True
    q_positive = True
    for tau_sign in (-1, 0, 1):
        alpha, xi = alpha_xi(fx, tau_sign)
        tau = _tau(fx, tau_sign)
        atomwise &= fx["Delta"] * alpha * tau == xi * (fx["kappa"] + fx["gamma"])
        for r in (-1, 1):
            q = common_reference(fx, tau_sign, r)
            q_positive &= q > 0
            for label in (0, 1):
                mixed = (
                    raw_mass(fx, label, 1, tau_sign, r)
                    + raw_mass(fx, label, -1, tau_sign, r)
                ) / 2
                common &= mixed == q

    moments = moment_matching(fx)
    moment_ok = (
        moments["EY0"] == fx["gamma"]
        and moments["EY1"] == fx["gamma"]
        and moments["ETY0"] == fx["eta"] * fx["gamma"]
        and moments["ETY1"] == fx["eta"] * fx["gamma"]
    )
    budget_ok = abs(fx["eta"]) <= fx["b"] and abs(fx["gamma"]) <= fx["a"] and abs(fx["kappa"]) <= fx["a"]
    target_ok = abs(fx["Delta"]) == fx["m_rho"] * fx["a"] * fx["b"] / (1024 * fx["v0"])

    bounded = True
    outcome_positive = True
    for label in (0, 1):
        for z in (-1, 1):
            beta, propensity, mu = _label_parameters(fx, label, z)
            bounded &= abs(beta) <= fx["B0"] and abs(propensity) <= fx["B0"] and abs(mu) <= fx["B0"]
            for tau_sign in (-1, 0, 1):
                tau = _tau(fx, tau_sign)
                u = tau - propensity
                bounded &= abs(tau) <= fx["B0"] and abs(u) <= fx["B0"]
                for r in (-1, 1):
                    y = fx["A"] * r
                    epsilon = y - beta * tau - mu
                    bounded &= abs(y) <= fx["B0"] and abs(epsilon) <= fx["B0"]
                    outcome_positive &= raw_mass(fx, label, z, tau_sign, r) > 0

    g1_g2 = all(
        direct_raw_gram(fx, label, same_coordinate=True, sign_product=1)
        == likelihood_energy(fx, label)
        for label in (0, 1)
    )
    return {
        "channel": bool(channel),
        "equal_variance": bool(equal_variance),
        "common_reference": bool(common and atomwise and q_positive),
        "moment_matching": bool(moment_ok),
        "budgets": bool(budget_ok),
        "target_separation": bool(target_ok),
        "boundedness": bool(bounded and outcome_positive),
        "g1_g2": bool(g1_g2),
    }


def _jsonable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {key: _jsonable(item) for key, item in value.items()}
    return value


def main() -> int:
    fixtures = {
        "central": make_rational_fixture(B0=3, v0=1, a=1, b=1, n=16),
        "near_zero_variance": make_rational_fixture(
            B0=3, v0=Fraction(1, 10**6), a=1, b=1, n=16
        ),
        "near_saturation": make_rational_fixture(
            B0=3, v0=Fraction(2999**2, 1000**2), a=1, b=1, n=16
        ),
        "a_zero": make_rational_fixture(B0=3, v0=1, a=0, b=1, n=16),
        "b_zero": make_rational_fixture(B0=3, v0=1, a=1, b=0, n=16),
    }
    audits = {name: audit_fixture(fx) for name, fx in fixtures.items()}
    passed = all(all(items.values()) for items in audits.values())
    report = {
        "status": "PASS" if passed else "FAIL",
        "fixtures": audits,
        "central_K0": likelihood_energy(fixtures["central"], 0),
        "central_K1": likelihood_energy(fixtures["central"], 1),
        "central_log_chi2_upper_0": log_mixture_chi_square_upper(fixtures["central"], 0),
        "central_log_chi2_upper_1": log_mixture_chi_square_upper(fixtures["central"], 1),
    }
    print(json.dumps(_jsonable(report), indent=2, sort_keys=True))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
