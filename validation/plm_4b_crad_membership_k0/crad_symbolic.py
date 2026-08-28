"""Exact arithmetic checks for the frozen c_rad membership audit.

This module is validation support, not an authoritative theorem source.
"""

from fractions import Fraction as F


def admissible_crad(c: F) -> bool:
    return c > 0


def lambda_rho(c: F) -> F:
    if not admissible_crad(c):
        raise ValueError("the repaired construction requires fixed c_rad > 0")
    return min(F(1), F(192, 23) * c)


def normalized_coefficients(lam: F) -> tuple[F, F, F, F]:
    """Coefficients multiplying s or t in the four active constraints."""
    return (
        F(23, 192) * lam,  # P outcome class
        F(23, 384) * lam,  # O propensity class
        F(23, 384) * lam,  # M outcome class
        F(23, 384) * lam,  # M propensity class (using m_rho <= 1/64)
    )


def p_common_identity(v0: F, eta: F, gamma: F) -> F:
    delta = 2 * eta * gamma / v0
    kappa = gamma + delta * eta
    return delta * (v0 + eta * eta) - eta * (kappa + gamma)


def o_common_identity(v0: F, gamma: F, eta: F) -> F:
    delta = gamma * eta / (v0 + gamma * gamma)
    return delta * (v0 + gamma * gamma) - gamma * eta


def target_coefficients(v0: F, m_rho: F, lam: F) -> tuple[F, F, F]:
    denominator = 1024 * (v0 + m_rho * m_rho / 16)
    return (
        lam * m_rho / (512 * v0),
        lam * m_rho / denominator,
        lam * lam * m_rho / denominator,
    )


def entropy_certificate(N: int, budget: F) -> bool:
    """Certify the ceiling step on the nonparametric branch.

    p=ceil(exp(64*N*budget^2)) <= 2 exp(64*N*budget^2).
    Hence log(32 p^2) <= log(128)+128*N*budget^2.
    Since e>2 gives log(128)<8, N*budget^2>=8 implies the
    manuscript's bound log(32 p^2)<129*N*budget^2.
    """
    if N < 1 or budget < 0:
        raise ValueError("N>=1 and budget>=0 are required")
    return F(N) * budget * budget >= 8


def three_point_moments(v0: F, L: F, mean: F) -> tuple[F, F, F, F, F]:
    p_plus = (v0 + mean * mean + L * mean) / (2 * L * L)
    p_minus = (v0 + mean * mean - L * mean) / (2 * L * L)
    p_zero = 1 - (v0 + mean * mean) / (L * L)
    total = p_plus + p_minus + p_zero
    computed_mean = L * p_plus - L * p_minus
    second = L * L * (p_plus + p_minus)
    variance = second - computed_mean * computed_mean
    return total, computed_mean, second, variance, min(p_plus, p_minus, p_zero)


def all_n_branch(n: int, budget: F) -> str:
    if n < 1 or budget < 0:
        raise ValueError("n>=1 and budget>=0 are required")
    if budget == 0:
        return "zero-component"
    if n < 16:
        return "q-dominated-small-n"
    # budget^2 >= n^{-1/2} iff n * budget^4 >= 1; this is exact.
    if F(n) * budget**4 >= 1:
        return "nonparametric"
    return "q-dominated-small-budget"


def p_zero_budget() -> int:
    # ceil(exp(64*N*0)) = ceil(1) = 1.
    return 1
