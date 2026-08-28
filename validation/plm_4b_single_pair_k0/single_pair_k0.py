"""Exact finite checks for PLM-4B-SINGLE-PAIR-LIFT-K0.

This module certifies only finite algebraic microcosms.  The general theorem
is carried by the accompanying symbolic certificates.
"""

from fractions import Fraction as F
from math import ceil, isqrt, log2, sqrt


def allocate_walsh_bands(counts):
    total = sum(int(v) for v in counts.values())
    m = max(1, ceil(log2(total + 1)))
    cursor = 1
    bands = {}
    for name, count in counts.items():
        count = int(count)
        bands[name] = tuple(range(cursor, cursor + count))
        cursor += count
    assert cursor - 1 <= 2**m - 1
    return {"m": m, "support_size": 2**m, "bands": bands}


def walsh_table(m, frequencies):
    return [
        tuple(F(1 if ((x & j).bit_count() % 2 == 0) else -1) for x in range(2**m))
        for j in frequencies
    ]


def gram_matrix(table):
    support = len(table[0]) if table else 1
    return [
        [sum((row[x] * col[x] for x in range(support)), F(0)) / support for col in table]
        for row in table
    ]


def is_tag_free(component_marginals):
    values = list(component_marginals.values())
    return not values or all(value == values[0] for value in values[1:])


def class_inventory(p_p, p_o, p_m, p_ab, mutate_include_ab=False):
    outcome = 1 + 4 * p_p + 2 * p_m
    propensity = 1 + 2 * p_o + 2 * p_m
    outcome_bands = ["P", "M"]
    propensity_bands = ["O", "M"]
    if mutate_include_ab:
        outcome += 2 * p_ab
        propensity += 2 * p_ab
        outcome_bands.append("ab")
        propensity_bands.append("ab")
    outcome_reference = max(1, p_p, p_m)
    propensity_reference = max(1, p_o, p_m)
    return {
        "outcome_size": outcome,
        "propensity_size": propensity,
        "outcome_public_bands": tuple(outcome_bands),
        "propensity_public_bands": tuple(propensity_bands),
        "outcome_count_gate": outcome <= 7 * outcome_reference,
        "propensity_count_gate": propensity <= 5 * propensity_reference,
    }


def zero_budget_legal(function_values):
    return len(set(function_values)) <= 1


def active_large_branches(n, a, s, b, t):
    q = 1 / sqrt(n)
    if n < 16:
        return set()
    active = set()
    if float(s * s) >= q and s > 0 and b > 0:
        active.add("P")
    if float(t * t) >= q and t > 0 and a > 0:
        active.add("O")
    if float(a * a + b * b) >= q and a > 0 and b > 0:
        active.add("ab")
    w = min(s, t)
    if float(w * w) >= q and w > 0:
        active.add("M")
    return active


def _three_point_coefficients(mean, v0, L):
    side = (v0 + mean * mean) / (2 * L * L)
    return {
        -L: (side, mean * (-L) / (2 * L * L)),
        F(0): (F(1) - (v0 + mean * mean) / (L * L), F(0)),
        L: (side, mean * L / (2 * L * L)),
    }


def _p_like(eta, gamma, v0, L, A):
    delta = 2 * eta * gamma / v0
    kappa = gamma + delta * eta
    coeffs = _three_point_coefficients(eta, v0, L)
    out = {}
    for label in (0, 1):
        for z in (-1, 1):
            masses = {}
            for u, (alpha, xi) in coeffs.items():
                for r in (-1, 1):
                    if label == 0:
                        mass = F(1, 2) * (alpha + z * xi) * (1 + r * z * gamma / A)
                    else:
                        mass = F(1, 2) * (alpha - z * xi) * (1 + r * (delta * u + z * kappa) / A)
                    masses[(u, r)] = mass
            out[(label, z)] = masses
    return out


def _o_like(gamma, eta, v0, L, A):
    delta = gamma * eta / (v0 + gamma * gamma)
    coeffs = _three_point_coefficients(gamma, v0, L)
    out = {}
    for label in (0, 1):
        for z in (-1, 1):
            masses = {}
            for u, (alpha, xi) in coeffs.items():
                for r in (-1, 1):
                    treatment = alpha + z * xi
                    response = 1 + r * (z * eta / A if label == 0 else delta * u / A)
                    masses[(u, r)] = F(1, 2) * treatment * response
            out[(label, z)] = masses
    return out


def raw_family(name):
    v0 = F(1)
    m_rho = F(1, 64)
    L = F(1) + 2 * m_rho
    A = F(2)
    half = F(1, 2)
    if name == "P":
        return _p_like(m_rho * half / 4, half / 256, v0, L, A)
    if name == "ab":
        return _p_like(m_rho * half / 4, half / 512, v0, L, A)
    if name in {"O", "M"}:
        return _o_like(m_rho * half / 4, half / 256, v0, L, A)
    raise ValueError(name)


def common_reference_equal(family):
    atoms = family[(0, -1)].keys()
    for atom in atoms:
        q0 = (family[(0, -1)][atom] + family[(0, 1)][atom]) / 2
        q1 = (family[(1, -1)][atom] + family[(1, 1)][atom]) / 2
        if q0 != q1:
            return False
    return True


def likelihood_energy(family, label):
    energy = F(0)
    for atom in family[(label, -1)]:
        minus = family[(label, -1)][atom]
        plus = family[(label, 1)][atom]
        q = (minus + plus) / 2
        h = (plus - minus) / (2 * q)
        energy += q * h * h
    return energy


def finite_mixture_chi_square(energy, n_samples, p):
    return (((1 + energy) ** n_samples + (1 - energy) ** n_samples) / 2 - 1) / p


def raw_q_family(n):
    root = isqrt(n)
    if root * root != n:
        raise ValueError("exact rational q check requires square n")
    b0 = F(4)
    v0 = F(1)
    m_rho = F(1, 64)
    L = F(1) + 2 * m_rho
    d = min(F(3), b0 / 16, b0 / 16)
    theta = d / root
    treatment = _three_point_coefficients(F(0), v0, L)
    p_t = {u: alpha for u, (alpha, _xi) in treatment.items()}
    out = {-1: {}, 1: {}}
    for sign in (-1, 1):
        for u, probability in p_t.items():
            for r in (-1, 1):
                out[sign][(u, r)] = probability * F(1, 2) * (
                    1 + 2 * r * sign * theta * u / b0
                )
    out["energy"] = 4 * theta * theta * v0 / (b0 * b0)
    return out
