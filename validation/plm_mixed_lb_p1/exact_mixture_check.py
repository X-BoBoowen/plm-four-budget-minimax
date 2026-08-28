"""Exact transcription checker for the frozen PLM mixed-face mixture.

All arithmetic is rational.  This module checks finite identities only; it is
not used as a proof of the asymptotic theorem.
"""

from fractions import Fraction as F


def channel_kernel(gamma: F, b: F, b_prime: F, delta: F) -> F:
    """Return the exact one-sample centered-channel inner product."""
    if abs(delta) >= 1:
        raise ValueError("the reference law requires |delta| < 1")
    return (
        gamma * gamma
        + b * b_prime
        - delta * gamma * (b + b_prime)
    ) / (1 - delta * delta)


def closed_chi_square(N: int, p: int, kernel: F) -> F:
    """Return {[(1+K)^N+(1-K)^N]/2-1}/p exactly."""
    if N < 1 or p < 1:
        raise ValueError("N and p must be positive integers")
    return (((1 + kernel) ** N + (1 - kernel) ** N) / 2 - 1) / p


def _grid_size(p: int) -> int:
    size = 1
    while size <= p:
        size *= 2
    return size


def _walsh(j: int, x: int) -> int:
    """The nonconstant Walsh character indexed by j=0,1,... on a dyadic grid."""
    return -1 if (((j + 1) & x).bit_count() % 2) else 1


def raw_pair_inner_product(
    *,
    p: int,
    j: int,
    sigma: int,
    j_prime: int,
    sigma_prime: int,
    gamma: F,
    b: F,
    delta: F,
) -> F:
    """Directly sum p_a p_a'/q over a finite Walsh grid and binary channels."""
    if p < 1 or not (0 <= j < p and 0 <= j_prime < p):
        raise ValueError("coordinate index outside [0,p)")
    if sigma not in (-1, 1) or sigma_prime not in (-1, 1):
        raise ValueError("signs must be -1 or +1")
    if abs(delta) >= 1:
        raise ValueError("the reference law requires |delta| < 1")

    size = _grid_size(p)
    total = F(0)
    for x in range(size):
        phi = _walsh(j, x)
        phi_prime = _walsh(j_prime, x)
        for t in (-1, 1):
            for y in (-1, 1):
                q = F(1 + delta * t * y, 4 * size)
                mass = F(
                    1 + delta * t * y + sigma * phi * (gamma * t + b * y),
                    4 * size,
                )
                mass_prime = F(
                    1
                    + delta * t * y
                    + sigma_prime * phi_prime * (gamma * t + b * y),
                    4 * size,
                )
                if q <= 0:
                    raise ValueError("reference mass is not positive")
                if mass < 0 or mass_prime < 0:
                    raise ValueError("component mass is negative")
                total += mass * mass_prime / q
    return total


def enumerate_mixture_chi_square(
    N: int, p: int, gamma: F, b: F, delta: F
) -> F:
    """Enumerate every one of the 4p^2 latent coordinate/sign pairs exactly."""
    if N < 1 or p < 1:
        raise ValueError("N and p must be positive integers")
    total = F(0)
    for j in range(p):
        for sigma in (-1, 1):
            for j_prime in range(p):
                for sigma_prime in (-1, 1):
                    gram = raw_pair_inner_product(
                        p=p,
                        j=j,
                        sigma=sigma,
                        j_prime=j_prime,
                        sigma_prime=sigma_prime,
                        gamma=gamma,
                        b=b,
                        delta=delta,
                    )
                    total += gram**N
    return total / (2 * p) ** 2 - 1
