"""Frozen DIMSEL-INVEST-A0 finite probes.

Numerical SDP output is evidence only.  Exact identities in this module are
separately exposed so that they can be audited without trusting the solver.
"""

from fractions import Fraction
import cvxpy as cp
import numpy as np


def compositions(total: int, parts: int):
    if parts == 1:
        return [(total,)]
    out = []
    for first in range(total + 1):
        for tail in compositions(total - first, parts - 1):
            out.append((first,) + tail)
    return out


def rooted_mass_cap(n: int, c: Fraction) -> Fraction:
    """Necessary mass cap from CD plus E[Q_r] <= n*c*p_r."""
    one_minus_nc = Fraction(1) - n * c
    return c / (c + one_minus_nc * one_minus_nc)


def moment_matrix(p, counts, weights):
    p = np.asarray(p, dtype=float)
    counts = np.asarray(counts, dtype=float)
    weights = np.asarray(weights, dtype=float)
    n = counts[0].sum()
    errors = counts / n - p
    return np.einsum("k,ki,kj->ij", weights, errors, errors)


def exact_uniform_five_law():
    """Uniformly omit one category and take one copy of each other category."""
    p = np.full(5, 0.2)
    counts = []
    for omitted in range(5):
        k = np.ones(5, dtype=int)
        k[omitted] = 0
        counts.append(tuple(int(x) for x in k))
    return p, counts, np.full(5, 0.2)


def exact_five_category_counterexample():
    """Exact primal/dual certificate at p=(3,3,3,3,13)/25.

    The dual matrix is a positive combination of two orthogonal projections,
    so its positive semidefiniteness does not depend on floating arithmetic.
    """
    p = (Fraction(3, 25),) * 4 + (Fraction(13, 25),)
    counts = []
    weights = []
    for i in range(4):
        k = [0] * 5
        k[i], k[4] = 1, 3
        counts.append(tuple(k))
        weights.append(Fraction(161, 950))
    for i in range(4):
        for j in range(i + 1, 4):
            k = [0] * 5
            k[i], k[j], k[4] = 1, 1, 2
            counts.append(tuple(k))
            weights.append(Fraction(51, 950))

    m = tuple(
        tuple((p[i] if i == j else Fraction(0)) - p[i] * p[j] for j in range(5))
        for i in range(5)
    )
    s = []
    for i in range(5):
        row = []
        for j in range(5):
            value = Fraction(0)
            for k, w in zip(counts, weights):
                ei = Fraction(k[i], 4) - p[i]
                ej = Fraction(k[j], 4) - p[j]
                value += w * ei * ej
            row.append(value)
        s.append(tuple(row))
    s = tuple(s)

    value = Fraction(263, 1824)
    scaled_m = tuple(tuple(value * m[i][j] for j in range(5)) for i in range(5))

    z = (1, 1, 1, 1, -4)
    u, v = Fraction(175, 76), Fraction(125, 228)
    g = []
    for i in range(5):
        row = []
        for j in range(5):
            pa = (Fraction(1) if i == j and i < 4 else Fraction(0))
            if i < 4 and j < 4:
                pa -= Fraction(1, 4)
            pb = Fraction(z[i] * z[j], 20)
            row.append(u * pa + v * pb)
        g.append(tuple(row))
    g = tuple(g)

    dual_trace = sum(g[i][j] * m[j][i] for i in range(5) for j in range(5))
    losses = []
    for k in compositions(4, 5):
        e = [Fraction(k[i], 4) - p[i] for i in range(5)]
        losses.append(sum(e[i] * g[i][j] * e[j] for i in range(5) for j in range(5)))

    return {
        "p": p,
        "counts": tuple(counts),
        "weights": tuple(weights),
        "value": value,
        "primal_moment": s,
        "scaled_mass_matrix": scaled_m,
        "dual_matrix": g,
        "dual_projection_coefficients": (u, v),
        "dual_trace": dual_trace,
        "dual_losses": tuple(losses),
        "active_loss_count": sum(loss == value for loss in losses),
    }


def direct_minimax_sdp(p, solver="CLARABEL"):
    """Solve the fixed d=n=4, 70-count minimax SDP for one mass vector."""
    p = np.asarray(p, dtype=float)
    if p.shape != (5,) or np.min(p) <= 0 or abs(p.sum() - 1.0) > 1e-10:
        raise ValueError("p must be a strictly positive five-category mass vector")

    counts = np.asarray(compositions(4, 5), dtype=float)
    q = counts / 4.0
    errors = q - p
    atoms = np.einsum("ki,kj->kij", errors, errors)
    m = np.diag(p) - np.outer(p, p)

    alpha = cp.Variable(len(counts), nonneg=True)
    t = cp.Variable(nonneg=True)
    s_expr = sum(alpha[k] * atoms[k] for k in range(len(counts)))
    psd_constraint = t * m - s_expr >> 0
    problem = cp.Problem(cp.Minimize(t), [cp.sum(alpha) == 1, psd_constraint])

    try:
        problem.solve(solver=solver, tol_gap_abs=1e-9, tol_feas=1e-9, tol_gap_rel=1e-9)
    except Exception:
        problem.solve(solver="SCS", eps=2e-7, max_iters=100000)

    if alpha.value is None or t.value is None:
        return {
            "status": str(problem.status),
            "value": float("nan"),
            "simplex_residual": float("inf"),
            "psd_residual": float("inf"),
            "support_size": 0,
        }

    av = np.asarray(alpha.value, dtype=float)
    tv = float(t.value)
    s = np.einsum("k,kij->ij", av, atoms)
    slack = tv * m - s
    simplex_residual = max(abs(av.sum() - 1.0), max(0.0, -float(av.min())))
    psd_residual = max(0.0, -float(np.linalg.eigvalsh((slack + slack.T) / 2).min()))
    return {
        "status": str(problem.status),
        "value": tv,
        "simplex_residual": simplex_residual,
        "psd_residual": psd_residual,
        "support_size": int(np.sum(av > 1e-7)),
        "weights": av,
        "counts": counts.astype(int),
        "dual_psd": np.asarray(psd_constraint.dual_value, dtype=float),
    }
