"""Frozen ALS-CORE-K0 sequential CP-ALS map and diagnostics.

The generated-factor identities avoid materializing the dense tensor but are
algebraically identical to TensorLy 0.9.0's unregularized Gauss--Seidel update.
No pseudoinverse or numerical repair is used.
"""

from __future__ import annotations

from typing import Dict, Iterable, Tuple

import numpy as np


Array = np.ndarray
Factors = Tuple[Array, Array, Array]


def _normalize_columns(matrix: Array) -> Array:
    norms = np.linalg.norm(matrix, axis=0)
    if np.any(norms == 0):
        raise ValueError("zero Gaussian column")
    return matrix / norms


def generate_random_model(r: int, n: int, seed: int) -> Factors:
    if r < 1 or n < r:
        raise ValueError("require 1 <= r <= n")
    rng = np.random.RandomState(seed)
    return tuple(_normalize_columns(rng.standard_normal((n, r))) for _ in range(3))  # type: ignore[return-value]


def generate_orthogonal_model(r: int) -> Factors:
    if r < 1:
        raise ValueError("require r >= 1")
    eye = np.eye(r)
    return eye.copy(), eye.copy(), eye.copy()


def init_factors(n: int, k: int, seed: int) -> Factors:
    if n < 1 or k < 1:
        raise ValueError("require n,k >= 1")
    rng = np.random.RandomState(seed)
    return tuple(rng.random_sample((n, k)) for _ in range(3))  # type: ignore[return-value]


def _validate_shapes(true_factors: Factors, factors: Factors) -> Tuple[int, int, int]:
    n, r = true_factors[0].shape
    n2, k = factors[0].shape
    if n != n2:
        raise ValueError("true and model ambient dimensions differ")
    if any(u.shape != (n, r) for u in true_factors):
        raise ValueError("inconsistent true-factor shapes")
    if any(f.shape != (n, k) for f in factors):
        raise ValueError("inconsistent model-factor shapes")
    return n, r, k


def mode_update(
    true_factors: Factors, factors: Factors, mode: int
) -> Tuple[Array, Array]:
    """Return the unique unregularized least-squares mode update and Gram.

    Raises ``numpy.linalg.LinAlgError`` when the Khatri--Rao Gram is singular,
    matching the frozen no-pseudoinverse semantics.
    """

    _validate_shapes(true_factors, factors)
    if mode not in (0, 1, 2):
        raise ValueError("mode must be 0, 1, or 2")
    others = [idx for idx in (0, 1, 2) if idx != mode]
    p, q = others
    gram = (factors[p].T @ factors[p]) * (factors[q].T @ factors[q])
    cross = (true_factors[p].T @ factors[p]) * (
        true_factors[q].T @ factors[q]
    )
    mttkrp = true_factors[mode] @ cross
    updated = np.linalg.solve(gram.T, mttkrp.T).T
    return updated, gram


def _gram_diagnostics(gram: Array, prefix: str) -> Dict[str, float]:
    symmetric = (gram + gram.T) / 2.0
    eigenvalues = np.linalg.eigvalsh(symmetric)
    smallest = float(eigenvalues[0])
    largest = float(eigenvalues[-1])
    condition = float(np.linalg.cond(gram))
    return {
        f"gram_min_eig_{prefix}": smallest,
        f"gram_max_eig_{prefix}": largest,
        f"gram_condition_{prefix}": condition,
    }


def als_sweep(
    a: Array, b: Array, c: Array, x: Array, y: Array, z: Array
) -> Tuple[Array, Array, Array, Dict[str, float]]:
    true_factors: Factors = (a, b, c)
    current = [x, y, z]
    diagnostics: Dict[str, float] = {}
    for mode, label in enumerate(("x", "y", "z")):
        updated, gram = mode_update(true_factors, tuple(current), mode)  # type: ignore[arg-type]
        diagnostics.update(_gram_diagnostics(gram, label))
        current[mode] = updated
    return current[0], current[1], current[2], diagnostics


def loss_components(
    a: Array, b: Array, c: Array, x: Array, y: Array, z: Array
) -> Dict[str, float]:
    true_norm_sq = float(
        np.sum((a.T @ a) * (b.T @ b) * (c.T @ c))
    )
    model_norm_sq = float(
        np.sum((x.T @ x) * (y.T @ y) * (z.T @ z))
    )
    inner = float(np.sum((a.T @ x) * (b.T @ y) * (c.T @ z)))
    raw_loss_sq = true_norm_sq + model_norm_sq - 2.0 * inner
    scale = max(true_norm_sq + model_norm_sq + 2.0 * abs(inner), 1.0)
    if raw_loss_sq < -1e-10 * scale:
        raise FloatingPointError(f"negative algebraic loss squared: {raw_loss_sq}")
    loss_sq = max(raw_loss_sq, 0.0)
    return {
        "true_norm_sq": true_norm_sq,
        "model_norm_sq": model_norm_sq,
        "inner_product": inner,
        "loss_sq_raw": raw_loss_sq,
        "relative_loss": float(np.sqrt(loss_sq / true_norm_sq)),
        "loss_identity_roundoff": float(raw_loss_sq - loss_sq),
    }


def relative_loss(
    a: Array, b: Array, c: Array, x: Array, y: Array, z: Array
) -> float:
    return loss_components(a, b, c, x, y, z)["relative_loss"]


def _safe_column_correlations(true: Array, factor: Array) -> Array:
    norms = np.linalg.norm(factor, axis=0)
    result = np.zeros((true.shape[1], factor.shape[1]))
    nonzero = norms > 0
    if np.any(nonzero):
        result[:, nonzero] = (true.T @ factor[:, nonzero]) / norms[nonzero]
    return result


def _pair_metrics(u: Array, v: Array, fu: Array, fv: Array, label: str) -> Dict[str, float]:
    left = u.T @ fu
    right = v.T @ fv
    diagonal = float(np.sum((left * right) ** 2))
    total = float(
        np.sum(np.sum(left**2, axis=0) * np.sum(right**2, axis=0))
    )
    off_diagonal = max(total - diagonal, 0.0)
    ratio = diagonal / total if total > 0 else float("nan")
    return {
        f"pair_diag_energy_{label}": diagonal,
        f"pair_offdiag_energy_{label}": off_diagonal,
        f"pair_diag_ratio_{label}": ratio,
    }


def compute_metrics(
    a: Array, b: Array, c: Array, x: Array, y: Array, z: Array
) -> Dict[str, float]:
    metrics = loss_components(a, b, c, x, y, z)
    correlations = [
        _safe_column_correlations(u, f)
        for u, f in zip((a, b, c), (x, y, z))
    ]
    score = np.abs(correlations[0] * correlations[1] * correlations[2])
    best_per_true = np.max(score, axis=1)
    occupancy = np.argmax(score, axis=0)
    counts = np.bincount(occupancy, minlength=a.shape[1])
    metrics.update(
        {
            "coverage_fraction": float(np.mean(best_per_true >= 0.5)),
            "coverage_score_min": float(np.min(best_per_true)),
            "coverage_score_mean": float(np.mean(best_per_true)),
            "duplicate_excess": float(np.sum(np.maximum(counts - 1, 0))),
            "occupied_components": float(np.count_nonzero(counts)),
        }
    )
    metrics.update(_pair_metrics(b, c, y, z, "yz"))
    metrics.update(_pair_metrics(a, c, x, z, "xz"))
    metrics.update(_pair_metrics(a, b, x, y, "xy"))
    factor_norms = np.array([np.linalg.norm(f) for f in (x, y, z)])
    column_norms = np.concatenate([np.linalg.norm(f, axis=0) for f in (x, y, z)])
    metrics.update(
        {
            "factor_fro_min": float(np.min(factor_norms)),
            "factor_fro_max": float(np.max(factor_norms)),
            "column_norm_min": float(np.min(column_norms)),
            "column_norm_max": float(np.max(column_norms)),
        }
    )
    return metrics


def _finite_values(items: Iterable[float]) -> bool:
    return all(np.isfinite(value) for value in items)


def run_trajectory(
    *,
    model: str,
    r: int,
    n: int,
    k: int,
    seed: int,
    max_sweeps: int,
    epsilon: float,
) -> Dict[str, object]:
    if model == "random":
        true_factors = generate_random_model(r, n, 1_000_003 + seed)
    elif model == "orthogonal":
        if n != r:
            raise ValueError("orthogonal model requires n=r")
        true_factors = generate_orthogonal_model(r)
    else:
        raise ValueError("unknown model")
    factors = init_factors(n, k, 2_000_003 + seed)
    rows = []
    previous_loss = None
    success_sweep = None
    status = "OK"

    for sweep in range(max_sweeps + 1):
        metrics = compute_metrics(*true_factors, *factors)
        current_loss = metrics["relative_loss"]
        metrics.update(
            {
                "model": model,
                "r": r,
                "n": n,
                "k": k,
                "seed": seed,
                "sweep": sweep,
                "would_source_stop": bool(
                    previous_loss is not None
                    and abs(previous_loss - current_loss) < 1e-8
                ),
                "status": "SUCCESS" if current_loss <= epsilon else "OK",
            }
        )
        rows.append(metrics)
        if current_loss <= epsilon:
            success_sweep = sweep
            status = "SUCCESS"
            break
        if sweep == max_sweeps:
            break
        previous_loss = current_loss
        try:
            x, y, z, gram_metrics = als_sweep(*true_factors, *factors)
            if not all(np.all(np.isfinite(f)) for f in (x, y, z)):
                status = "NONFINITE"
                break
            factors = (x, y, z)
            rows[-1].update(gram_metrics)
        except np.linalg.LinAlgError:
            status = "SINGULAR_UPDATE"
            rows[-1]["status"] = status
            break

    return {
        "rows": rows,
        "status": status,
        "success_sweep": success_sweep,
    }
