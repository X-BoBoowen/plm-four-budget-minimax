"""Exact rational audit for the frozen K10 common-stochastic family.

This program is a falsification/consistency aid.  Analytic certificates carry
the minimax proof and quantifier arguments.
"""

from __future__ import annotations

from fractions import Fraction
import json
import math
from typing import Dict


def _f(value) -> Fraction:
    return value if isinstance(value, Fraction) else Fraction(value)


def _sqrt_square(value: Fraction) -> Fraction:
    value = _f(value)
    numerator = math.isqrt(value.numerator)
    denominator = math.isqrt(value.denominator)
    if numerator * numerator != value.numerator or denominator * denominator != value.denominator:
        raise ValueError("exact fixtures require square-rational v0")
    return Fraction(numerator, denominator)


def make_fixture(*, B0, v0, s, t, n: int, delta_multiplier=1) -> Dict[str, Fraction]:
    B0, v0, s, t = map(_f, (B0, v0, s, t))
    root = _sqrt_square(v0)
    if not (B0 >= 3 and 0 < v0 < B0 * B0 and 0 <= s <= 1 and 0 <= t <= 1 and n >= 1):
        raise ValueError("fixture is outside the frozen strict-interior budget model")
    m_rho = min(Fraction(1, 64), v0 / (4 * B0), (B0 - root) / 4)
    w = min(s, t)
    gamma = m_rho * w / 4
    eta = w / 256
    Delta = _f(delta_multiplier) * gamma * eta / (v0 + gamma * gamma)
    return {
        "B0": B0,
        "v0": v0,
        "s": s,
        "t": t,
        "w": w,
        "n": Fraction(n),
        "N": Fraction(2 * n),
        "A": B0 / 2,
        "root_v0": root,
        "m_rho": m_rho,
        "L": root + 2 * m_rho,
        "gamma": gamma,
        "eta": eta,
        "Delta": Delta,
    }


def tau(fx: Dict[str, Fraction], tau_sign: int) -> Fraction:
    if tau_sign not in (-1, 0, 1):
        raise ValueError("tau_sign must be -1, 0, or 1")
    return tau_sign * fx["L"]


def treatment_probabilities(fx: Dict[str, Fraction], mean) -> Dict[int, Fraction]:
    mean = _f(mean)
    v0, L = fx["v0"], fx["L"]
    return {
        1: (v0 + mean * mean + L * mean) / (2 * L * L),
        -1: (v0 + mean * mean - L * mean) / (2 * L * L),
        0: 1 - (v0 + mean * mean) / (L * L),
    }


def treatment_moments(fx: Dict[str, Fraction], mean) -> Dict[str, Fraction]:
    probs = treatment_probabilities(fx, mean)
    L = fx["L"]
    total = sum(probs.values(), Fraction(0))
    first = L * (probs[1] - probs[-1])
    second = L * L * (probs[1] + probs[-1])
    return {"total": total, "mean": first, "second": second, "variance": second - first * first}


def _label_parameters(fx: Dict[str, Fraction], label: int, z: int):
    if label == 0:
        return Fraction(0), z * fx["gamma"], z * fx["eta"]
    if label == 1:
        return fx["Delta"], z * fx["gamma"], Fraction(0)
    raise ValueError("label must be 0 or 1")


def raw_mass(fx: Dict[str, Fraction], label: int, z: int, tau_sign: int, r: int) -> Fraction:
    if z not in (-1, 1) or r not in (-1, 1):
        raise ValueError("z and r must be signs")
    beta, propensity, mu = _label_parameters(fx, label, z)
    treatment = treatment_probabilities(fx, propensity)[tau_sign]
    outcome = Fraction(1, 2) * (1 + r * (beta * tau(fx, tau_sign) + mu) / fx["A"])
    return treatment * outcome


def alpha_xi(fx: Dict[str, Fraction], tau_sign: int):
    plus = treatment_probabilities(fx, fx["gamma"])[tau_sign]
    minus = treatment_probabilities(fx, -fx["gamma"])[tau_sign]
    return (plus + minus) / 2, (plus - minus) / 2


def common_reference(fx: Dict[str, Fraction], tau_sign: int, r: int) -> Fraction:
    alpha, xi = alpha_xi(fx, tau_sign)
    return Fraction(1, 2) * (alpha + r * xi * fx["eta"] / fx["A"])


def public_class_audit(fx: Dict[str, Fraction], *, public_label=None):
    label_blind = public_label is None
    return {
        "label_blind": label_blind,
        "pi_size": "2p",
        "mu_size": "2p+1",
        "all_truths_members": label_blind,
        "zero_approximation": label_blind,
        "actual_coordinate_exposed": False,
        "actual_sign_exposed": False,
    }


def stochastic_budget_bounds(fx: Dict[str, Fraction]):
    w, s, t = fx["w"], fx["s"], fx["t"]
    if w == 0:
        return {
            "degenerate_zero": True,
            "log_cardinality": True,
            "outcome_ratio": Fraction(0),
            "propensity_ratio": Fraction(0),
            "outcome": True,
            "propensity": True,
        }
    # ceil(e^x)<=2e^x and log(128)<5.  In the nonparametric branch,
    # 2*n*w^2>=8, hence 256*n*w^2+5 < 258*n*w^2.
    log_cardinality = 5 < 2 * fx["n"] * w * w
    outcome_upper = 46 * fx["eta"] * w
    propensity_upper = 46 * fx["gamma"] * w
    outcome_ratio = outcome_upper / (3 * s)
    propensity_ratio = propensity_upper / (3 * t)
    return {
        "degenerate_zero": False,
        "log_cardinality": bool(log_cardinality),
        "outcome_upper": outcome_upper,
        "propensity_upper": propensity_upper,
        "outcome_ratio": outcome_ratio,
        "propensity_ratio": propensity_ratio,
        "outcome": outcome_ratio < s,
        "propensity": propensity_ratio < t,
    }


def likelihood_coefficient(fx: Dict[str, Fraction], label: int, tau_sign: int, r: int) -> Fraction:
    alpha, xi = alpha_xi(fx, tau_sign)
    if label == 0:
        e = fx["eta"] / fx["A"]
        return (xi + r * alpha * e) / (alpha + r * xi * e)
    if label == 1:
        return xi / alpha
    raise ValueError("label must be 0 or 1")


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
    fx: Dict[str, Fraction], label: int, same_coordinate: bool, sign_product: int
) -> Fraction:
    if not same_coordinate:
        return Fraction(0)
    if sign_product not in (-1, 1):
        raise ValueError("sign_product must be -1 or 1")
    energy = Fraction(0)
    for tau_sign in (-1, 0, 1):
        for r in (-1, 1):
            difference = raw_mass(fx, label, 1, tau_sign, r) - raw_mass(
                fx, label, -1, tau_sign, r
            )
            reference = common_reference(fx, tau_sign, r)
            energy += difference * difference / (4 * reference)
    return sign_product * energy


def log_chi_square_upper(fx: Dict[str, Fraction], label: int) -> Fraction:
    return fx["N"] * likelihood_energy(fx, label) - 64 * fx["N"] * fx["w"] ** 2


def closure_branch(*, n: int, s, t) -> str:
    s, t = _f(s), _f(t)
    w = min(s, t)
    if w == 0:
        return "trivial_w_zero"
    if n < 16:
        return "native_q_small_n"
    if n * w ** 4 < 1:
        return "native_q_small_budget"
    return "nonparametric"


def audit_fixture(fx: Dict[str, Fraction]):
    channel = True
    equal_variance = True
    for mean in (fx["gamma"], -fx["gamma"]):
        probs = treatment_probabilities(fx, mean)
        moments = treatment_moments(fx, mean)
        channel &= sum(probs.values(), Fraction(0)) == 1 and min(probs.values()) > 0
        equal_variance &= moments["mean"] == mean and moments["variance"] == fx["v0"]

    raw_normalization = True
    outcome_positivity = True
    plm_moments = True
    boundedness = fx["L"] < fx["B0"]
    for label in (0, 1):
        for z in (-1, 1):
            beta, propensity, mu = _label_parameters(fx, label, z)
            total = ey = ety = Fraction(0)
            for tau_sign in (-1, 0, 1):
                treatment_value = tau(fx, tau_sign)
                boundedness &= abs(treatment_value - propensity) <= fx["B0"]
                for r in (-1, 1):
                    mass = raw_mass(fx, label, z, tau_sign, r)
                    y = fx["A"] * r
                    epsilon = y - beta * treatment_value - mu
                    total += mass
                    ey += mass * y
                    ety += mass * treatment_value * y
                    outcome_positivity &= mass > 0
                    boundedness &= all(
                        value <= fx["B0"]
                        for value in map(abs, (y, beta, propensity, mu, epsilon))
                    )
            expected_ey = beta * propensity + mu
            expected_ety = beta * (fx["v0"] + propensity * propensity) + mu * propensity
            raw_normalization &= total == 1
            plm_moments &= ey == expected_ey and ety == expected_ety

    common = True
    reference_positive = True
    atomwise = True
    for tau_sign in (-1, 0, 1):
        alpha, xi = alpha_xi(fx, tau_sign)
        atomwise &= fx["Delta"] * alpha * tau(fx, tau_sign) == xi * fx["eta"]
        for r in (-1, 1):
            reference = common_reference(fx, tau_sign, r)
            reference_positive &= reference > 0
            for label in (0, 1):
                mixed = (
                    raw_mass(fx, label, 1, tau_sign, r)
                    + raw_mass(fx, label, -1, tau_sign, r)
                ) / 2
                common &= mixed == reference

    public = public_class_audit(fx)
    branch = closure_branch(n=int(fx["n"]), s=fx["s"], t=fx["t"])
    stochastic = stochastic_budget_bounds(fx)
    stochastic_ok = branch != "nonparametric" or all(
        stochastic[key] for key in ("log_cardinality", "outcome", "propensity")
    )
    g1_g2 = all(
        direct_raw_gram(fx, label, True, 1) == likelihood_energy(fx, label)
        for label in (0, 1)
    )
    energy_bounds = (
        likelihood_energy(fx, 0) <= fx["w"] ** 2 / 9
        and likelihood_energy(fx, 1) <= fx["w"] ** 2 / 256
    )
    target = fx["Delta"] == (
        fx["m_rho"] * fx["w"] ** 2 / (1024 * (fx["v0"] + fx["gamma"] ** 2))
    )
    return {
        "channel": bool(channel),
        "equal_variance": bool(equal_variance),
        "raw_normalization": bool(raw_normalization),
        "outcome_positivity": bool(outcome_positivity),
        "plm_moments": bool(plm_moments),
        "boundedness": bool(boundedness),
        "common_reference": bool(common and atomwise and reference_positive),
        "public_interface": bool(public["label_blind"] and public["all_truths_members"]),
        "stochastic_budgets": bool(stochastic_ok),
        "g1_g2": bool(g1_g2),
        "energy_bounds": bool(energy_bounds),
        "target_separation": bool(target),
    }


def _jsonable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {key: _jsonable(item) for key, item in value.items()}
    return value


def main() -> int:
    fixtures = {
        "central": make_fixture(B0=3, v0=1, s=1, t=1, n=16),
        "s_smaller": make_fixture(B0=3, v0=1, s=Fraction(1, 8), t=1, n=4096),
        "t_smaller": make_fixture(B0=3, v0=1, s=1, t=Fraction(1, 8), n=4096),
        "near_zero_variance": make_fixture(B0=3, v0=Fraction(1, 10**6), s=1, t=1, n=16),
        "near_saturation": make_fixture(B0=3, v0=Fraction(2999**2, 1000**2), s=1, t=1, n=16),
        "zero_s": make_fixture(B0=3, v0=1, s=0, t=1, n=16),
        "zero_t": make_fixture(B0=3, v0=1, s=1, t=0, n=16),
    }
    audits = {name: audit_fixture(fx) for name, fx in fixtures.items()}
    passed = all(all(items.values()) for items in audits.values())
    report = {
        "status": "PASS" if passed else "FAIL",
        "fixtures": audits,
        "central_K0": likelihood_energy(fixtures["central"], 0),
        "central_K1": likelihood_energy(fixtures["central"], 1),
        "boundary_log_chi2_0": log_chi_square_upper(
            make_fixture(B0=3, v0=1, s=Fraction(1, 2), t=1, n=16), 0
        ),
    }
    print(json.dumps(_jsonable(report), indent=2, sort_keys=True))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
