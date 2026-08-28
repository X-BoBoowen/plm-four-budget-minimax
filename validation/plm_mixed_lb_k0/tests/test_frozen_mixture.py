import math
from fractions import Fraction


def h_n(k, n_obs):
    return ((1 + k) ** n_obs + (1 - k) ** n_obs) / 2


def channel_inner_product(gamma, b, bp, delta):
    total = Fraction(0)
    for t in (-1, 1):
        for y in (-1, 1):
            q = (1 + delta * t * y) / 4
            h = (gamma * t + b * y) / (1 + delta * t * y)
            hp = (gamma * t + bp * y) / (1 + delta * t * y)
            total += q * h * hp
    return total


def test_binary_joint_mass_expansion_exact():
    fixtures = [
        (Fraction(1, 17), Fraction(1, 13), Fraction(1, 11)),
        (Fraction(-1, 19), Fraction(1, 23), Fraction(-1, 7)),
    ]
    for beta, pi, mu in fixtures:
        for t in (-1, 1):
            for y in (-1, 1):
                lhs = (1 + t * pi) * (1 + y * (beta * t + mu))
                rhs = 1 + t * pi + y * (mu + beta * pi) + y * t * (beta + pi * mu)
                assert lhs == rhs


def test_channel_inner_product_exact():
    fixtures = [
        (Fraction(1, 32), Fraction(1, 7), Fraction(1, 9), Fraction(1, 64)),
        (Fraction(1, 64), Fraction(-1, 8), Fraction(1, 10), Fraction(1, 128)),
    ]
    for gamma, b, bp, delta in fixtures:
        enumerated = channel_inner_product(gamma, b, bp, delta)
        claimed = (gamma**2 + b * bp - delta * gamma * (b + bp)) / (1 - delta**2)
        assert enumerated == claimed


def test_alternative_channel_collapses_to_gamma_squared():
    for gamma, delta in [(Fraction(1, 64), Fraction(1, 256)), (Fraction(1, 31), Fraction(1, 97))]:
        b = delta * gamma
        k = (gamma**2 + b**2 - 2 * delta * gamma * b) / (1 - delta**2)
        assert k == gamma**2


def test_exact_latent_pair_enumeration():
    k = Fraction(1, 100)
    p = 7
    n_obs = 5
    off_diagonal = 4 * p * (p - 1)
    diagonal = p * (2 * (1 + k) ** n_obs + 2 * (1 - k) ** n_obs)
    direct_chi = Fraction(off_diagonal, 4 * p**2) + diagonal / (4 * p**2) - 1
    claimed = (((1 + k) ** n_obs + (1 - k) ** n_obs) / 2 - 1) / p
    assert direct_chi == claimed


def test_known_infeasible_single_direction_fixture():
    assert h_n(0.01, 1000) - 1 > 100


def test_known_infeasible_unscaled_propensity_fixture():
    assert 2 * math.sqrt(18) / 3 > 1


def test_frozen_scaled_propensity_fixture_passes():
    alpha = 1 / 64
    assert 2 * alpha * math.sqrt(18) / 3 < 1


def test_frozen_probabilities_and_variance_at_boundary():
    rho = Fraction(1, 4)
    alpha = Fraction(1, 64)
    gamma = alpha * rho
    delta = alpha * rho**2
    assert gamma < 1
    assert rho + delta < 1
    assert 1 - gamma**2 >= Fraction(1, 3)


def test_rational_float_consistency_for_k0():
    rho = Fraction(1, 4)
    alpha = Fraction(1, 64)
    gamma = alpha * rho
    delta = alpha * rho**2
    k0 = (gamma**2 + rho**2 - 2 * delta * gamma * rho) / (1 - delta**2)
    assert k0 <= 2 * rho**2
    assert math.isclose(float(k0), k0.numerator / k0.denominator, rel_tol=0, abs_tol=1e-15)


def test_unmatched_ty_fixture_exposes_constant_channel():
    gamma = Fraction(1, 64)
    rho = Fraction(1, 4)
    delta = gamma * rho
    c_null_without_mu = Fraction(0)
    c_alt = delta
    assert c_alt - c_null_without_mu == delta


def main():
    tests = sorted((name, value) for name, value in globals().items() if name.startswith("test_") and callable(value))
    failures = []
    for name, test in tests:
        try:
            test()
            print(f"PASS {name}")
        except Exception as exc:  # pragma: no cover - diagnostic runner
            failures.append((name, repr(exc)))
            print(f"FAIL {name}: {exc!r}")
    print(f"SUMMARY {len(tests) - len(failures)}/{len(tests)} passed")
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
