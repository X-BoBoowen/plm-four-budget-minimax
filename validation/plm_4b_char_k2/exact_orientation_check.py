"""Exact-rational transcription checks for the two K2 orientations.

This module deliberately implements only finite mass and Gram calculations.
It is not a minimax proof and does not search for witnesses.
"""

from fractions import Fraction as F


def orientation_parameters(orientation, primary, capacity):
    primary = F(primary)
    capacity = F(capacity)
    gamma = primary / 64
    if orientation == "O":
        secondary = capacity
    elif orientation == "P":
        secondary = capacity / 4
    else:
        raise ValueError("orientation must be 'O' or 'P'")
    return {
        "gamma": gamma,
        "secondary": secondary,
        "delta": gamma * secondary,
    }


def _coefficients(orientation, label, pars):
    gamma = pars["gamma"]
    secondary = pars["secondary"]
    delta = pars["delta"]
    if orientation == "O":
        return (gamma, secondary) if label == 0 else (gamma, delta * gamma)
    if orientation == "P":
        return (secondary, gamma) if label == 0 else (F(0), gamma)
    raise ValueError("orientation must be 'O' or 'P'")


def raw_cell_mass(orientation, label, t, y, signed_feature, pars):
    c, d = _coefficients(orientation, label, pars)
    delta = pars["delta"]
    return (1 + delta * t * y + signed_feature * (c * t + d * y)) / 4


def centered_channel_kernel(delta, c, d, c_prime=None, d_prime=None):
    if c_prime is None:
        c_prime = c
    if d_prime is None:
        d_prime = d
    return (
        c * c_prime
        + d * d_prime
        - delta * (c * d_prime + d * c_prime)
    ) / (1 - delta * delta)


def _label_kernel(orientation, label, pars):
    c, d = _coefficients(orientation, label, pars)
    return centered_channel_kernel(pars["delta"], c, d)


def closed_form_chi2(orientation, label, sample_size, pars):
    k = _label_kernel(orientation, label, pars)
    even_moment = ((1 + k) ** sample_size + (1 - k) ** sample_size) / 2
    return (even_moment - 1) / 2


def enumerated_chi2(orientation, label, sample_size, pars):
    # Two exactly orthogonal Walsh characters on a two-point design.
    walsh = ((1, 1), (1, -1))
    components = [(j, sigma) for j in range(2) for sigma in (-1, 1)]
    delta = pars["delta"]

    def joint_mass(component, x, t, y):
        j, sigma = component
        return F(1, 2) * raw_cell_mass(
            orientation, label, t, y, sigma * walsh[j][x], pars
        )

    def reference_mass(x, t, y):
        return F(1, 2) * (1 + delta * t * y) / 4

    total = F(0)
    for first in components:
        for second in components:
            gram = sum(
                joint_mass(first, x, t, y)
                * joint_mass(second, x, t, y)
                / reference_mass(x, t, y)
                for x in range(2)
                for t in (-1, 1)
                for y in (-1, 1)
            )
            total += gram ** sample_size
    return total / (len(components) ** 2) - 1
