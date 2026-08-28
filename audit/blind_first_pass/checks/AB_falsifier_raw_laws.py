"""Independent raw-mass falsifier for PLM-4B-AB-NATIVE-K9.

This file deliberately does not import ``verify_exact_identities``.  It
rebuilds the six atoms from the two original conditional distributions and
returns the first failed frozen constraint.
"""

from fractions import Fraction
import json
import math


def _f(value):
    return value if isinstance(value, Fraction) else Fraction(value)


def _sqrt_square(value):
    value = _f(value)
    x = math.isqrt(value.numerator)
    y = math.isqrt(value.denominator)
    if x * x != value.numerator or y * y != value.denominator:
        raise ValueError("exact falsifier fixtures require square-rational v0")
    return Fraction(x, y)


def run_falsifier(
    *,
    B0,
    v0,
    a,
    b,
    n,
    delta_multiplier=1,
    kappa_shift=0,
    public_gmu=("0",),
    public_gpi=("0",),
):
    B0, v0, a, b = map(_f, (B0, v0, a, b))
    root = _sqrt_square(v0)
    m_rho = min(Fraction(1, 64), v0 / (4 * B0), (B0 - root) / 4)
    L = root + 2 * m_rho
    A = B0 / 2
    eta = m_rho * b / 4
    gamma = a / 512
    Delta = _f(delta_multiplier) * 2 * eta * gamma / v0
    kappa = gamma + Delta * eta + _f(kappa_shift)

    def tprob(m):
        return {
            1: (v0 + m * m + L * m) / (2 * L * L),
            -1: (v0 + m * m - L * m) / (2 * L * L),
            0: 1 - (v0 + m * m) / (L * L),
        }

    def mass(label, z, tau_sign, r):
        if label == 0:
            beta, pi, mu = Fraction(0), z * eta, z * gamma
        else:
            beta, pi, mu = Delta, -z * eta, z * kappa
        tau = tau_sign * L
        return tprob(pi)[tau_sign] * Fraction(1, 2) * (
            1 + r * (beta * tau + mu) / A
        )

    normalization = True
    positivity = True
    equal_variance = True
    boundedness = True
    moment_matching = True
    signatures = {}
    moments = {}
    for label in (0, 1):
        signature = []
        for tau_sign in (-1, 0, 1):
            for r in (-1, 1):
                signature.append((mass(label, 1, tau_sign, r) + mass(label, -1, tau_sign, r)) / 2)
        signatures[label] = tuple(signature)
        for z in (-1, 1):
            beta = Fraction(0) if label == 0 else Delta
            pi = z * eta if label == 0 else -z * eta
            mu = z * gamma if label == 0 else z * kappa
            probs = tprob(pi)
            normalization &= sum(probs.values(), Fraction(0)) == 1
            positivity &= min(probs.values()) > 0
            mean = L * (probs[1] - probs[-1])
            second = L * L * (probs[1] + probs[-1])
            equal_variance &= mean == pi and second - mean * mean == v0
            normalization &= sum(
                mass(label, z, tau_sign, r)
                for tau_sign in (-1, 0, 1)
                for r in (-1, 1)
            ) == 1
            ey = Fraction(0)
            ety = Fraction(0)
            for tau_sign in (-1, 0, 1):
                tau = tau_sign * L
                u = tau - pi
                boundedness &= abs(tau) <= B0 and abs(u) <= B0
                for r in (-1, 1):
                    atom = mass(label, z, tau_sign, r)
                    positivity &= atom > 0
                    y = A * r
                    epsilon = y - beta * tau - mu
                    boundedness &= (
                        abs(y) <= B0
                        and abs(beta) <= B0
                        and abs(pi) <= B0
                        and abs(mu) <= B0
                        and abs(epsilon) <= B0
                    )
                    ey += atom * y
                    ety += atom * tau * y
            moments[(label, z)] = (ey, ety)
            moment_matching &= ey == z * gamma and ety == eta * gamma

    common_reference = signatures[0] == signatures[1]
    public_interface = tuple(public_gmu) == ("0",) and tuple(public_gpi) == ("0",)
    budgets = abs(eta) <= b and abs(gamma) <= a and abs(kappa) <= a
    target_separation = abs(Delta) == m_rho * a * b / (1024 * v0)
    constraints = {
        "normalization": bool(normalization),
        "positivity": bool(positivity),
        "equal_variance": bool(equal_variance),
        "boundedness": bool(boundedness),
        "budgets": bool(budgets),
        "moment_matching": bool(moment_matching),
        "common_reference": bool(common_reference),
        "target_separation": bool(target_separation),
        "public_interface": bool(public_interface),
    }
    first_failure = next((name for name, ok in constraints.items() if not ok), None)
    return {
        **constraints,
        "all_constraints": first_failure is None,
        "first_failure": first_failure,
        "one_observation_signature_0": signatures[0],
        "one_observation_signature_1": signatures[1],
        "two_sample_discrepancy_source": "shared latent Walsh coordinate/sign",
        "n": n,
    }


def _jsonable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, tuple):
        return [_jsonable(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _jsonable(item) for key, item in value.items()}
    return value


def main():
    fixtures = {
        "central": dict(B0=3, v0=1, a=1, b=1, n=16),
        "a_zero": dict(B0=3, v0=1, a=0, b=1, n=16),
        "b_zero": dict(B0=3, v0=1, a=1, b=0, n=16),
        "n_1": dict(B0=3, v0=1, a=1, b=1, n=1),
        "n_15": dict(B0=3, v0=1, a=1, b=1, n=15),
        "near_zero": dict(B0=3, v0=Fraction(1, 10**6), a=1, b=1, n=16),
        "near_saturation": dict(B0=3, v0=Fraction(2999**2, 1000**2), a=1, b=1, n=16),
    }
    reports = {name: run_falsifier(**kwargs) for name, kwargs in fixtures.items()}
    corrupted = {
        "delta_x2": run_falsifier(B0=3, v0=1, a=1, b=1, n=16, delta_multiplier=2),
        "public_leak": run_falsifier(
            B0=3, v0=1, a=1, b=1, n=16, public_gmu=("0", "phi_1")
        ),
    }
    passed = all(report["all_constraints"] for report in reports.values())
    passed &= not corrupted["delta_x2"]["all_constraints"]
    passed &= not corrupted["public_leak"]["all_constraints"]
    print(
        json.dumps(
            _jsonable({"status": "PASS" if passed else "FAIL", "fixtures": reports, "corruptions": corrupted}),
            indent=2,
            sort_keys=True,
        )
    )
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
