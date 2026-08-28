"""Frozen Probe A primitives for the d=3, n=4 categorical SDP."""

from __future__ import annotations

from itertools import combinations_with_replacement
import math

import cvxpy as cp
import numpy as np


def compositions(total: int, parts: int):
    if total < 0 or parts < 1:
        raise ValueError("total must be nonnegative and parts positive")
    if parts == 1:
        return [(total,)]
    out = []
    for first in range(total + 1):
        for tail in compositions(total - first, parts - 1):
            out.append((first,) + tail)
    return out


def validate_mass(p):
    p = np.asarray(p, dtype=float)
    if p.shape != (4,) or not np.all(np.isfinite(p)):
        raise ValueError("p must be a finite four-category vector")
    if float(np.min(p)) <= 0 or abs(float(np.sum(p)) - 1.0) > 1e-10:
        raise ValueError("p must be strictly positive and sum to one")
    return p


def _add_mass(store, label, raw):
    p = np.sort(np.asarray(raw, dtype=float))
    validate_mass(p)
    key = tuple(float(x) for x in np.round(p, 15))
    if key not in store:
        store[key] = (label, p)


def frozen_masses():
    """Return exactly the result-blind mass union frozen in PROBE_RULES.md."""
    store = {}
    _add_mass(store, "uniform", [0.25] * 4)

    for denominator in (32, 48, 64, 96, 128):
        for r in range(1, denominator // 4):
            _add_mass(
                store,
                f"one_heavy_Q{denominator}",
                [r / denominator] * 3 + [(denominator - 3 * r) / denominator],
            )
        for r in range(1, denominator // 2):
            remaining = denominator - 2 * r
            if remaining > 0 and remaining % 2 == 0:
                _add_mass(
                    store,
                    f"two_pair_Q{denominator}",
                    [r / denominator] * 2 + [remaining / (2 * denominator)] * 2,
                )

    for denominator in (8, 10, 12, 16):
        for mass in combinations_with_replacement(range(1, denominator), 4):
            if sum(mass) == denominator:
                _add_mass(
                    store,
                    f"staircase_Q{denominator}",
                    [x / denominator for x in mass],
                )

    rng = np.random.default_rng(20260813)
    for concentration in (0.08, 0.2, 0.5, 1.0, 2.0, 8.0):
        draws = rng.dirichlet(np.full(4, concentration), size=64)
        for p in draws:
            if float(np.min(p)) >= 1e-7:
                _add_mass(store, f"dirichlet_{concentration}", p)

    masses = list(store.values())
    if len(masses) > 900:
        raise RuntimeError(f"frozen batch exceeds 900: {len(masses)}")
    return masses


def solve_primal(p, solver="CLARABEL"):
    p = validate_mass(p)
    counts = np.asarray(compositions(4, 4), dtype=float)
    errors = counts / 4.0 - p
    atoms = np.einsum("ki,kj->kij", errors, errors)
    mass = np.diag(p) - np.outer(p, p)

    alpha = cp.Variable(len(counts), nonneg=True)
    t = cp.Variable(nonneg=True)
    moment = sum(alpha[index] * atoms[index] for index in range(len(counts)))
    psd = t * mass - moment >> 0
    problem = cp.Problem(cp.Minimize(t), [cp.sum(alpha) == 1, psd])

    kwargs = {}
    if solver == "CLARABEL":
        kwargs = {"tol_gap_abs": 1e-10, "tol_feas": 1e-10, "tol_gap_rel": 1e-10,
                  "max_iter": 1000}
    elif solver == "SCS":
        kwargs = {"eps": 2e-8, "max_iters": 200000}
    try:
        problem.solve(solver=solver, verbose=False, **kwargs)
    except Exception as exc:
        return {
            "status": f"solver_error:{type(exc).__name__}",
            "value": math.nan,
            "simplex_residual": math.inf,
            "psd_residual": math.inf,
            "mass_residual": abs(float(np.sum(p)) - 1.0),
            "support_size": 0,
            "solver": solver,
        }

    if alpha.value is None or t.value is None:
        return {
            "status": str(problem.status),
            "value": math.nan,
            "simplex_residual": math.inf,
            "psd_residual": math.inf,
            "mass_residual": abs(float(np.sum(p)) - 1.0),
            "support_size": 0,
            "solver": solver,
        }

    weights = np.asarray(alpha.value, dtype=float)
    value = float(t.value)
    numeric_moment = np.einsum("k,kij->ij", weights, atoms)
    slack = value * mass - numeric_moment
    slack = (slack + slack.T) / 2
    return {
        "status": str(problem.status),
        "value": value,
        "simplex_residual": max(
            abs(float(np.sum(weights)) - 1.0), max(0.0, -float(np.min(weights)))
        ),
        "psd_residual": max(0.0, -float(np.linalg.eigvalsh(slack).min())),
        "mass_residual": abs(float(np.sum(p)) - 1.0),
        "support_size": int(np.sum(weights > 1e-8)),
        "solver": solver,
        "weights": weights,
        "counts": counts.astype(int),
        "dual_psd": None if psd.dual_value is None else np.asarray(psd.dual_value),
    }

