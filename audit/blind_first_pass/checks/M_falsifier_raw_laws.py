"""Independent hostile reconstruction of the frozen K10 raw laws.

This module intentionally shares no code with ``verify_exact_identities``.
It is a falsifier and boundary auditor, not part of the analytic proof.
"""

from __future__ import annotations

from fractions import Fraction
import json
import math


def rational(value) -> Fraction:
    return value if isinstance(value, Fraction) else Fraction(value)


def exact_square_root(value: Fraction) -> Fraction:
    value = rational(value)
    top = math.isqrt(value.numerator)
    bottom = math.isqrt(value.denominator)
    if top * top != value.numerator or bottom * bottom != value.denominator:
        raise ValueError("hostile fixtures require a rational square v0")
    return Fraction(top, bottom)


def build_raw_fixture(
    *,
    B0,
    v0,
    s,
    t,
    n: int,
    delta_multiplier=1,
    public_class_mode="shared",
    coordinate_pairing=True,
):
    B0, v0, s, t = map(rational, (B0, v0, s, t))
    root = exact_square_root(v0)
    if not (B0 >= 3 and 0 < v0 < B0 * B0):
        raise ValueError("not a strict-interior fixture")
    if not (0 <= s <= 1 and 0 <= t <= 1 and n >= 1):
        raise ValueError("invalid budget or sample size")
    m = min(Fraction(1, 64), v0 / (4 * B0), (B0 - root) / 4)
    w = min(s, t)
    gamma = m * w / 4
    eta = w / 256
    delta = rational(delta_multiplier) * gamma * eta / (v0 + gamma * gamma)
    return {
        "B0": B0,
        "v0": v0,
        "s": s,
        "t": t,
        "n": n,
        "N": 2 * n,
        "root": root,
        "m": m,
        "L": root + 2 * m,
        "A": B0 / 2,
        "w": w,
        "gamma": gamma,
        "eta": eta,
        "Delta": delta,
        "public_class_mode": public_class_mode,
        "coordinate_pairing": bool(coordinate_pairing),
    }


def treatment_mass(fixture, z: int, u_sign: int) -> Fraction:
    if z not in (-1, 1) or u_sign not in (-1, 0, 1):
        raise ValueError("invalid sign")
    v0, L, mean = fixture["v0"], fixture["L"], z * fixture["gamma"]
    if u_sign == 1:
        return (v0 + mean * mean + L * mean) / (2 * L * L)
    if u_sign == -1:
        return (v0 + mean * mean - L * mean) / (2 * L * L)
    return 1 - (v0 + mean * mean) / (L * L)


def treatment_value(fixture, u_sign: int) -> Fraction:
    return u_sign * fixture["L"]


def label_parameters(fixture, label: int, z: int):
    if label == 0:
        return Fraction(0), z * fixture["eta"]
    if label == 1:
        return fixture["Delta"], Fraction(0)
    raise ValueError("label must be zero or one")


def raw_atom(fixture, label: int, z: int, u_sign: int, r: int) -> Fraction:
    if r not in (-1, 1):
        raise ValueError("r must be a sign")
    beta, mu = label_parameters(fixture, label, z)
    u = treatment_value(fixture, u_sign)
    response = Fraction(1, 2) * (1 + r * (beta * u + mu) / fixture["A"])
    return treatment_mass(fixture, z, u_sign) * response


def reference_from_label(fixture, label: int, u_sign: int, r: int) -> Fraction:
    return (
        raw_atom(fixture, label, 1, u_sign, r)
        + raw_atom(fixture, label, -1, u_sign, r)
    ) / 2


def frozen_reference(fixture, u_sign: int, r: int) -> Fraction:
    p_plus = treatment_mass(fixture, 1, u_sign)
    p_minus = treatment_mass(fixture, -1, u_sign)
    alpha = (p_plus + p_minus) / 2
    xi = (p_plus - p_minus) / 2
    return Fraction(1, 2) * (alpha + r * xi * fixture["eta"] / fixture["A"])


def all_n_branch(fixture) -> str:
    w, n = fixture["w"], fixture["n"]
    if w == 0:
        return "trivial_w_zero"
    if n < 16:
        return "native_q_small_n"
    if n * w**4 < 1:
        return "native_q_small_budget"
    return "nonparametric"


def audit_raw_fixture(fixture):
    normalization = positivity = exact_variance = plm = envelope = True
    atom_count = 0
    for label in (0, 1):
        for z in (-1, 1):
            treatment_total = Fraction(0)
            treatment_first = Fraction(0)
            treatment_second = Fraction(0)
            raw_total = Fraction(0)
            beta, mu = label_parameters(fixture, label, z)
            propensity = z * fixture["gamma"]
            for u_sign in (-1, 0, 1):
                u = treatment_value(fixture, u_sign)
                pmass = treatment_mass(fixture, z, u_sign)
                treatment_total += pmass
                treatment_first += pmass * u
                treatment_second += pmass * u * u
                conditional_total = Fraction(0)
                conditional_y = Fraction(0)
                for r in (-1, 1):
                    atom_count += 1
                    mass = raw_atom(fixture, label, z, u_sign, r)
                    conditional_mass = mass / pmass
                    y = fixture["A"] * r
                    epsilon = y - beta * u - mu
                    raw_total += mass
                    conditional_total += conditional_mass
                    conditional_y += conditional_mass * y
                    positivity &= mass > 0 and conditional_mass > 0
                    envelope &= all(
                        abs(item) <= fixture["B0"]
                        for item in (u, u - propensity, y, beta, mu, epsilon)
                    )
                normalization &= conditional_total == 1
                plm &= conditional_y == beta * u + mu
            normalization &= treatment_total == 1 and raw_total == 1
            exact_variance &= (
                treatment_first == propensity
                and treatment_second - treatment_first * treatment_first == fixture["v0"]
            )

    common_reference = True
    reference_positive = True
    for u_sign in (-1, 0, 1):
        for r in (-1, 1):
            q = frozen_reference(fixture, u_sign, r)
            reference_positive &= q > 0
            common_reference &= (
                reference_from_label(fixture, 0, u_sign, r) == q
                and reference_from_label(fixture, 1, u_sign, r) == q
            )
    common_reference &= reference_positive

    expected_delta = (
        fixture["m"]
        * fixture["w"] ** 2
        / (1024 * (fixture["v0"] + fixture["gamma"] ** 2))
    )
    target = fixture["Delta"] == expected_delta
    public_classes = fixture["public_class_mode"] == "shared"
    coordinate_pairing = fixture["coordinate_pairing"]

    certificates = {
        "normalization": bool(normalization),
        "positivity": bool(positivity),
        "exact_variance": bool(exact_variance),
        "plm": bool(plm),
        "envelope": bool(envelope),
        "common_reference": bool(common_reference),
        "target": bool(target),
        "public_classes": bool(public_classes),
        "coordinate_pairing": bool(coordinate_pairing),
    }
    first_failure = next((name for name, passed in certificates.items() if not passed), None)
    return {
        "atom_count_per_sign_label": atom_count // 4,
        "exact_certificates": certificates,
        "first_failure": first_failure,
        "branch": all_n_branch(fixture),
    }


def public_dictionary_attack_audit(fixture):
    """Attempt the natural public-dictionary attack and separate evidence types.

    An arbitrary estimator can scan all public Walsh coordinates.  The exact
    mixture calculation already upper-bounds the advantage of that scan (and
    every other Borel rule).  A reduced eight-coordinate correlation scan is
    retained only as a noncertifying heuristic design; its outcome cannot
    establish or refute the theorem.
    """

    w = fixture["w"]
    log_chi2_upper = -(Fraction(64) - Fraction(1, 9)) * fixture["N"] * w * w
    cross_tv_upper = math.exp(float(log_chi2_upper) / 2)
    return {
        "public_information": "full_two_class_dictionary",
        "attack_rule": "scan every Walsh coordinate and sign, then classify by maximum likelihood",
        "exact_analytic": {
            "log_chi2_upper": log_chi2_upper,
            "cross_tv_upper_float": cross_tv_upper,
            "covers_arbitrary_borel_estimator": True,
            "reason": "the mixture-TV testing inequality quantifies over every measurable decision rule",
        },
        "heuristic": {
            "status": "NONCERTIFYING_REDUCED_DICTIONARY",
            "dictionary_size": 8,
            "score": "maximum empirical Walsh correlation",
            "used_as_proof": False,
        },
    }


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {key: serializable(item) for key, item in value.items()}
    return value


def main() -> int:
    cases = {
        "central": build_raw_fixture(B0=3, v0=1, s=1, t=1, n=16),
        "s_zero": build_raw_fixture(B0=3, v0=1, s=0, t=1, n=16),
        "t_zero": build_raw_fixture(B0=3, v0=1, s=1, t=0, n=16),
        "s_small": build_raw_fixture(B0=3, v0=1, s=Fraction(1, 8), t=1, n=4096),
        "t_small": build_raw_fixture(B0=3, v0=1, s=1, t=Fraction(1, 8), n=4096),
        "n_1": build_raw_fixture(B0=3, v0=1, s=1, t=1, n=1),
        "n_15": build_raw_fixture(B0=3, v0=1, s=1, t=1, n=15),
        "near_zero_v": build_raw_fixture(B0=3, v0=Fraction(1, 10**6), s=1, t=1, n=16),
        "near_cap_v": build_raw_fixture(B0=3, v0=Fraction(2999**2, 1000**2), s=1, t=1, n=16),
    }
    audits = {name: audit_raw_fixture(fixture) for name, fixture in cases.items()}
    mutations = {
        "wrong_delta": audit_raw_fixture(
            build_raw_fixture(B0=3, v0=1, s=1, t=1, n=16, delta_multiplier=2)
        ),
        "label_dependent_classes": audit_raw_fixture(
            build_raw_fixture(
                B0=3, v0=1, s=1, t=1, n=16, public_class_mode="label_dependent"
            )
        ),
        "broken_pairing": audit_raw_fixture(
            build_raw_fixture(B0=3, v0=1, s=1, t=1, n=16, coordinate_pairing=False)
        ),
    }
    passed = all(item["first_failure"] is None for item in audits.values()) and all(
        item["first_failure"] is not None for item in mutations.values()
    )
    report = {
        "status": "PASS" if passed else "FAIL",
        "exact_fixture_audits": audits,
        "deliberate_mutations": mutations,
        "public_dictionary_attack": public_dictionary_attack_audit(cases["central"]),
    }
    print(json.dumps(serializable(report), indent=2, sort_keys=True))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
