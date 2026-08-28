"""Minimal exact and floating audit helpers for DIMSEL-K0.

Floating SDP output proposes candidates only.  The exact routines use
``fractions.Fraction`` and are the authority for promoted witnesses.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from typing import Iterable, Sequence


def count_vectors(n: int, categories: int, active: Sequence[int] | None = None):
    """Return every nonnegative categorical count vector summing to ``n``."""
    active_set = set(range(categories) if active is None else active)
    out = []

    def rec(prefix, left, index):
        if index == categories - 1:
            if index in active_set:
                out.append(tuple(prefix + [left]))
            elif left == 0:
                out.append(tuple(prefix + [0]))
            return
        choices = range(left + 1) if index in active_set else (0,)
        for value in choices:
            rec(prefix + [value], left - value, index + 1)

    rec([], n, 0)
    return out


def categorical_covariance(p: Sequence[Fraction], active: Sequence[int] | None = None):
    """Categorical covariance in edge coordinates relative to the first atom."""
    active = tuple(range(len(p))) if active is None else tuple(active)
    edge = active[1:]
    return tuple(
        tuple((p[i] if i == j else Fraction(0)) - p[i] * p[j] for j in edge)
        for i in edge
    )


def _quadratic(vector, matrix):
    return sum(vector[i] * matrix[i][j] * vector[j]
               for i in range(len(vector)) for j in range(len(vector)))


def _trace_product(left, right):
    return sum(left[i][j] * right[j][i]
               for i in range(len(left)) for j in range(len(left)))


def _determinant(matrix):
    size = len(matrix)
    if size == 0:
        return Fraction(1)
    if size == 1:
        return matrix[0][0]
    return sum(
        (-1 if col % 2 else 1)
        * matrix[0][col]
        * _determinant(tuple(tuple(row[j] for j in range(size) if j != col)
                             for row in matrix[1:]))
        for col in range(size)
    )


def is_psd_rational(matrix: Sequence[Sequence[Fraction]]) -> bool:
    """Check rational symmetric PSD by all principal minors."""
    size = len(matrix)
    if any(matrix[i][j] != matrix[j][i] for i in range(size) for j in range(size)):
        return False
    for order in range(1, size + 1):
        for indices in combinations(range(size), order):
            minor = tuple(tuple(matrix[i][j] for j in indices) for i in indices)
            if _determinant(minor) < 0:
                return False
    return True


def exact_ratio_certificate(
    p: Sequence[Fraction],
    gram: Sequence[Sequence[Fraction]],
    active: Sequence[int] | None = None,
):
    """Replay every legal count loss and return the exact normalized ratio."""
    active = tuple(i for i, mass in enumerate(p) if mass > 0) if active is None else tuple(active)
    edge = active[1:]
    if len(gram) != len(edge):
        raise ValueError("Gram dimension must equal active categories minus one")
    if not is_psd_rational(gram):
        raise ValueError("Gram matrix is not positive semidefinite")
    counts = count_vectors(3, len(p), active)
    losses = []
    for count in counts:
        error = tuple(Fraction(count[i], 3) - p[i] for i in edge)
        losses.append((count, _quadratic(error, gram)))
    covariance = categorical_covariance(p, active)
    variance = _trace_product(gram, covariance)
    numerator = min(loss for _, loss in losses)
    if variance <= 0:
        raise ValueError("Normalized certificate requires positive variance")
    return {
        "losses": tuple(losses),
        "numerator": numerator,
        "variance": variance,
        "ratio": numerator / variance,
        "strict_slack": numerator - variance / 5,
    }


def exact_moment_residual(p: Sequence[Fraction], law):
    """Return ``E[(q-p)(q-p)^T]-M(p)/5`` in three edge coordinates."""
    edge_p = tuple(p[1:])
    moment = [[Fraction(0) for _ in range(3)] for _ in range(3)]
    for count, weight in law:
        error = tuple(Fraction(count[i], 3) - edge_p[i - 1] for i in (1, 2, 3))
        for i in range(3):
            for j in range(3):
                moment[i][j] += weight * error[i] * error[j]
    covariance = categorical_covariance(p)
    return tuple(tuple(moment[i][j] - covariance[i][j] / 5 for j in range(3))
                 for i in range(3))


def certificate_for_ordered(p: Sequence[Fraction]):
    """Exact three-chart CD4 certificate for ``p0>=p1>=p2>=p3>0``."""
    p = tuple(Fraction(value) for value in p)
    if len(p) != 4 or sum(p) != 1 or min(p) <= 0:
        raise ValueError("p must have four positive masses summing to one")
    if not (p[0] >= p[1] >= p[2] >= p[3]):
        raise ValueError("masses must be ordered")
    if p[0] >= Fraction(4, 9):
        law = (
            ((3, 0, 0, 0), (9 * p[0] - 4) / 5),
            ((2, 1, 0, 0), 9 * p[1] / 5),
            ((2, 0, 1, 0), 9 * p[2] / 5),
            ((2, 0, 0, 1), 9 * p[3] / 5),
        )
        chart = "dominant"
    elif p[2] >= Fraction(1, 6):
        law = (
            ((0, 0, 3, 0), (6 * p[2] - 1) / 10),
            ((0, 1, 1, 1), 3 * p[3] / 5),
            ((0, 2, 1, 0), (6 * p[1] - 1) / 10),
            ((1, 0, 1, 1), 6 * p[3] / 5),
            ((1, 1, 1, 0), (3 * p[1] + 3 * p[2] - 3 * p[3] + 1) / 5),
            ((2, 0, 1, 0), (6 * p[0] + 3 * p[2] - 2) / 5),
            ((2, 1, 0, 0), (1 - 3 * p[2]) / 5),
        )
        chart = "balanced"
    else:
        # Here p0<4/9 and p2<1/6.  Ordering forces p0>1/3 and p1>1/6.
        law = (
            ((3, 0, 0, 0), Fraction(1, 10)),
            ((2, 1, 0, 0), 3 * (3 * p[0] - 1) / 5),
            ((1, 1, 1, 0), 9 * p[2] / 5),
            ((1, 1, 0, 1), 9 * p[3] / 5),
            ((1, 2, 0, 0), (18 * p[1] - 3) / 10),
        )
        chart = "split"
    return {"chart": chart, "law": tuple((count, weight) for count, weight in law if weight != 0)}


def _rational_rank(rows):
    matrix = [list(map(Fraction, row)) for row in rows]
    if not matrix:
        return 0
    rank = 0
    columns = len(matrix[0])
    for column in range(columns):
        pivot = next((row for row in range(rank, len(matrix)) if matrix[row][column]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        scale = matrix[rank][column]
        matrix[rank] = [value / scale for value in matrix[rank]]
        for row in range(len(matrix)):
            if row != rank and matrix[row][column]:
                factor = matrix[row][column]
                matrix[row] = [matrix[row][j] - factor * matrix[rank][j]
                               for j in range(columns)]
        rank += 1
        if rank == len(matrix):
            break
    return rank


def moment_affine_dimension(p: Sequence[Fraction]) -> int:
    """Exact affine dimension of the 20 target-centered moment matrices."""
    vectors = []
    for count in count_vectors(3, 4):
        error = tuple(Fraction(count[i], 3) - p[i] for i in (1, 2, 3))
        vectors.append((
            error[0] * error[0], error[0] * error[1], error[0] * error[2],
            error[1] * error[1], error[1] * error[2], error[2] * error[2],
        ))
    origin = vectors[0]
    return _rational_rank(tuple(tuple(row[j] - origin[j] for j in range(6))
                                for row in vectors[1:]))


def _is_positive_definite_rational(matrix):
    return all(_determinant(tuple(tuple(matrix[i][j] for j in range(order))
                                  for i in range(order))) > 0
               for order in range(1, len(matrix) + 1))


def lower_witnesses():
    """Exact representatives of the four pre-registered lower families."""
    embedded_p = (Fraction(5, 6), Fraction(1, 6), Fraction(0), Fraction(0))
    embedded_g = ((Fraction(1),),)
    dominant_p = (Fraction(11, 20),) + (Fraction(3, 20),) * 3
    dominant_g = tuple(tuple(Fraction(1) if i == j else Fraction(1, 18)
                               for j in range(3)) for i in range(3))
    two_level_p = (Fraction(3, 8), Fraction(3, 8), Fraction(1, 8), Fraction(1, 8))
    two_level_g = (
        (Fraction(0), Fraction(0), Fraction(0)),
        (Fraction(0), Fraction(24, 5), Fraction(8, 5)),
        (Fraction(0), Fraction(8, 5), Fraction(24, 5)),
    )
    asymmetric_p = (Fraction(62, 100), Fraction(15, 100),
                    Fraction(13, 100), Fraction(10, 100))
    off12, off13, off23 = Fraction(1, 5), Fraction(9, 25), Fraction(17, 20)
    g11 = (6 * asymmetric_p[2] * off12 + 6 * asymmetric_p[3] * off13) / (1 - 6 * asymmetric_p[1])
    g22 = (6 * asymmetric_p[1] * off12 + 6 * asymmetric_p[3] * off23) / (1 - 6 * asymmetric_p[2])
    g33 = (6 * asymmetric_p[1] * off13 + 6 * asymmetric_p[2] * off23) / (1 - 6 * asymmetric_p[3])
    asymmetric_g = ((g11, off12, off13), (off12, g22, off23), (off13, off23, g33))
    data = {
        "embedded": (embedded_p, embedded_g, (0, 1)),
        "dominant_tetrahedron": (dominant_p, dominant_g, None),
        "two_level": (two_level_p, two_level_g, None),
        "asymmetric": (asymmetric_p, asymmetric_g, None),
    }
    out = {}
    for name, (p, gram, active) in data.items():
        cert = exact_ratio_certificate(p, gram, active=active)
        cert.update({
            "p": p,
            "gram": gram,
            "gram_positive_definite": _is_positive_definite_rational(gram),
        })
        out[name] = cert
    return out


def heuristic_falsifier(random_samples: int = 32, seed: int = 20260813):
    """Run the frozen family/SDP attack; a non-hit deliberately proves nothing."""
    import numpy as np

    masses = []
    for a in (0.04, 0.08, 0.12, 0.15, 1 / 6, 0.18, 0.24):
        if 1 - 3 * a > 0:
            masses.append(np.array([1 - 3 * a, a, a, a]))
    for a in (0.06, 0.10, 0.15, 0.20, 0.24, 0.25, 0.30, 0.35, 0.40, 0.44):
        b = 0.5 - a
        masses.append(np.array(sorted((a, a, b, b), reverse=True)))
    masses.extend((
        np.array([0.4, 0.3, 0.2, 0.1]),
        np.array([0.34, 0.33, 0.32, 0.01]),
        np.array([0.62, 0.15, 0.13, 0.10]),
        np.array([0.300, 0.280, 0.230, 0.190]),
    ))
    rng = np.random.default_rng(seed)
    for alpha in (0.15, 0.5, 1.0, 3.0):
        for _ in range((random_samples + 3) // 4):
            masses.append(rng.dirichlet(np.full(4, alpha)))
    records = []
    for p in masses:
        result = solve_dual_sdp(p)
        records.append({
            "p": p.tolist(),
            "value": result["value"],
            "status": result["status"],
            "solver": result["solver"],
            "dual_psd_residual": result["dual_psd_residual"],
            "alpha_sum_residual": result["alpha_sum_residual"],
            "minimum_alpha": result["minimum_alpha"],
            "active_counts": [count for count, weight in zip(result["counts"], result["alpha"])
                              if weight > 1e-7],
        })
    exact_replays = lower_witnesses()
    promoted = sum(1 for certificate in exact_replays.values()
                   if certificate["strict_slack"] > 0)
    valid_records = [record for record in records
                     if record["status"] in {"optimal", "optimal_inaccurate"}
                     and np.isfinite(record["value"])
                     and record["value"] <= 0.200001
                     and record["dual_psd_residual"] >= -1e-6
                     and abs(record["alpha_sum_residual"]) <= 1e-6
                     and record["minimum_alpha"] >= -1e-8]
    worst = max(valid_records, key=lambda record: record["value"])
    return {
        "arithmetic": "HEURISTIC_FLOAT_PLUS_EXACT_REPLAY",
        "seed": seed,
        "mass_instances": len(records),
        "max_solver_value": worst["value"],
        "worst_solver_mass": worst["p"],
        "minimum_solver_psd_residual": min(record["dual_psd_residual"] for record in valid_records),
        "valid_solver_records": len(valid_records),
        "invalid_solver_records": len(records) - len(valid_records),
        "solver_above_exact_feasible_bound": sum(record["value"] > 0.200001
                                                   for record in records),
        "strict_counterexamples_promoted": promoted,
        "exact_replay_slacks": {name: str(certificate["strict_slack"])
                                for name, certificate in exact_replays.items()},
        "search_nonhit_is_proof": False,
        "records": records,
    }


def solve_dual_sdp(p):
    """Floating CD4 optimum for an interior four-mass vector."""
    import cvxpy as cp
    import numpy as np

    p = np.asarray(p, dtype=float)
    if p.shape != (4,) or np.min(p) <= 0 or abs(np.sum(p) - 1) > 1e-10:
        raise ValueError("p must be an interior four-mass probability vector")
    edge_p = p[1:]
    covariance = np.diag(edge_p) - np.outer(edge_p, edge_p)
    eigenvalues, eigenvectors = np.linalg.eigh(covariance)
    inv_sqrt = eigenvectors @ np.diag(1 / np.sqrt(eigenvalues)) @ eigenvectors.T
    counts = count_vectors(3, 4)
    normalized = []
    for count in counts:
        q = np.asarray(count[1:], dtype=float) / 3
        error = q - edge_p
        normalized.append(inv_sqrt @ np.outer(error, error) @ inv_sqrt)
    alpha = cp.Variable(len(counts), nonneg=True)
    z = cp.Variable()
    moment = sum(alpha[index] * normalized[index] for index in range(len(counts)))
    problem = cp.Problem(cp.Minimize(z), [cp.sum(alpha) == 1, moment << z * np.eye(3)])
    solver = "CLARABEL"
    try:
        problem.solve(solver=solver, tol_gap_abs=1e-10, tol_feas=1e-10, tol_gap_rel=1e-10)
    except cp.error.SolverError:
        # Near a support face, M^{-1/2} is badly conditioned.  SCS is only a
        # heuristic fallback; exact conclusions never depend on this status.
        solver = "SCS"
        problem.solve(solver=solver, eps=1e-7, max_iters=200000)
    alpha_value = np.asarray(alpha.value).reshape(-1)
    slack = z.value * np.eye(3) - sum(alpha_value[index] * normalized[index]
                                      for index in range(len(counts)))
    return {
        "status": problem.status,
        "solver": solver,
        "value": float(z.value),
        "alpha": alpha_value.tolist(),
        "counts": counts,
        "dual_psd_residual": float(np.linalg.eigvalsh(slack).min()),
        "alpha_sum_residual": float(alpha_value.sum() - 1),
        "minimum_alpha": float(alpha_value.min()),
    }
