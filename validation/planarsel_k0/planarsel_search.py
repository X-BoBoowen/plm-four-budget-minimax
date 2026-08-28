"""Minimal exact enumerator and seeded heuristic falsifier for PLANARSEL-K0."""

from __future__ import annotations

import argparse
import itertools
import json
import math
from fractions import Fraction


def enumerate_counts(m: int, n: int = 3):
    if m < 1 or n < 0:
        raise ValueError("m must be positive and n nonnegative")
    if m == 1:
        return [(n,)]
    out = []
    for first in range(n + 1):
        for tail in enumerate_counts(m - 1, n - first):
            out.append((first,) + tail)
    return out


def _quad(vector, gram):
    return sum(vector[i] * gram[i][j] * vector[j]
               for i in range(len(vector)) for j in range(len(vector)))


def _validate(points, masses, gram):
    if not points:
        raise ValueError("empty support")
    if len(points) != len(masses):
        raise ValueError("support/mass length mismatch")
    dimension = len(points[0])
    if dimension not in (1, 2):
        raise ValueError("only one- and two-coordinate frames are supported")
    if any(len(point) != dimension for point in points):
        raise ValueError("inconsistent coordinate dimension")
    if len(gram) != dimension or any(len(row) != dimension for row in gram):
        raise ValueError("Gram dimension mismatch")
    if any(gram[i][j] != gram[j][i] for i in range(dimension) for j in range(dimension)):
        raise ValueError("Gram matrix is not symmetric")
    if gram[0][0] <= 0:
        raise ValueError("Gram matrix is not positive definite")
    if dimension == 2 and gram[0][0] * gram[1][1] - gram[0][1] ** 2 <= 0:
        raise ValueError("Gram matrix is not positive definite")
    if any(mass <= 0 for mass in masses):
        raise ValueError("all support masses must be strictly positive")
    if sum(masses) != 1:
        raise ValueError("masses must sum to one")


def exact_r3(points, masses, gram):
    """Return an exact Fraction certificate for a fixed rational instance."""
    points = [[Fraction(value) for value in point] for point in points]
    masses = [Fraction(value) for value in masses]
    gram = [[Fraction(value) for value in row] for row in gram]
    _validate(points, masses, gram)
    m, dimension = len(points), len(points[0])
    mean = [sum(masses[i] * points[i][j] for i in range(m)) for j in range(dimension)]
    variance = sum(masses[i] * _quad([points[i][j] - mean[j] for j in range(dimension)], gram)
                   for i in range(m))
    if variance <= 0:
        raise ValueError("variance must be positive")
    counts = enumerate_counts(m, 3)
    errors = []
    for count in counts:
        average = [sum(Fraction(count[i], 3) * points[i][j] for i in range(m))
                   for j in range(dimension)]
        error = _quad([average[j] - mean[j] for j in range(dimension)], gram)
        errors.append((error, count))
    numerator = min(error for error, _ in errors)
    minimizers = [count for error, count in errors if error == numerator]
    return {
        "arithmetic": "EXACT_RATIONAL",
        "support_size": m,
        "points": points,
        "masses": masses,
        "gram": gram,
        "mean": mean,
        "variance": variance,
        "numerator": numerator,
        "ratio": numerator / variance,
        "minimizing_counts": minimizers,
        "count_vector_cardinality": len(counts),
        "residuals": {
            "mass_sum": sum(masses) - 1,
            "strictly_positive_masses": all(mass > 0 for mass in masses),
            "variance": variance,
            "minimizer_count_sums": [sum(count) - 3 for count in minimizers],
        },
    }


def float_r3(points, masses, gram):
    points = [[float(value) for value in point] for point in points]
    masses = [float(value) for value in masses]
    gram = [[float(value) for value in row] for row in gram]
    m, dimension = len(points), len(points[0])
    mean = [sum(masses[i] * points[i][j] for i in range(m)) for j in range(dimension)]
    variance = sum(masses[i] * _quad([points[i][j] - mean[j] for j in range(dimension)], gram)
                   for i in range(m))
    if variance <= 0:
        raise ValueError("variance must be positive")
    values = []
    for count in enumerate_counts(m, 3):
        average = [sum(count[i] * points[i][j] / 3.0 for i in range(m)) for j in range(dimension)]
        values.append((_quad([average[j] - mean[j] for j in range(dimension)], gram), count))
    numerator = min(value for value, _ in values)
    minimizers = [count for value, count in values if abs(value - numerator) <= 1e-14]
    return {
        "arithmetic": "HEURISTIC_FLOAT",
        "support_size": m,
        "mean": mean,
        "variance": variance,
        "numerator": numerator,
        "ratio": numerator / variance,
        "minimizing_counts": minimizers,
        "count_vector_cardinality": len(values),
    }


def _jsonable(value):
    if isinstance(value, Fraction):
        return f"{value.numerator}/{value.denominator}"
    if isinstance(value, tuple):
        return list(value)
    raise TypeError(type(value).__name__)


def exact_witnesses():
    F = Fraction
    gram = [[F(1), F(1, 2)], [F(1, 2), F(1)]]
    return {
        "L1": exact_r3([[F(0)], [F(1)]], [F(5, 6), F(1, 6)], [[F(1)]]),
        "L2": exact_r3([[F(0), F(0)], [F(1), F(0)], [F(0), F(1)]],
                       [F(7, 9), F(1, 9), F(1, 9)], gram),
        "L3": exact_r3([[F(0), F(0)], [F(1), F(0)], [F(0), F(1)], [F(1), F(1)]],
                       [F(22, 27), F(2, 27), F(2, 27), F(1, 27)], gram),
    }


def heuristic_search(samples: int = 20000, seed: int = 20260812):
    import numpy as np

    rng = np.random.default_rng(seed)
    results = {}
    for m in range(2, 7):
        best = None
        for index in range(samples):
            alpha = 0.12 if index % 4 == 0 else (0.5 if index % 4 == 1 else 1.0)
            masses = rng.dirichlet(np.full(m, alpha))
            points = rng.standard_normal((m, 2))
            if index % 5 == 0:
                points[:, 1] *= 10.0 ** rng.uniform(-5.0, -1.0)
            mean = masses @ points
            centered = points - mean
            variance = float(np.sum(masses * np.sum(centered * centered, axis=1)))
            if not math.isfinite(variance) or variance <= 1e-14:
                continue
            count_array = np.asarray(enumerate_counts(m, 3), dtype=float)
            averages = count_array @ points / 3.0
            errors = np.sum((averages - mean) ** 2, axis=1)
            position = int(np.argmin(errors))
            ratio = float(errors[position] / variance)
            if best is None or ratio > best["ratio"]:
                best = {
                    "arithmetic": "HEURISTIC_FLOAT",
                    "support_size": m,
                    "sample_index": index,
                    "masses": masses.tolist(),
                    "points": points.tolist(),
                    "mean": mean.tolist(),
                    "variance": variance,
                    "numerator": float(errors[position]),
                    "ratio": ratio,
                    "minimizing_counts": [count_array[position].astype(int).tolist()],
                    "count_vector_cardinality": len(count_array),
                    "residuals": {
                        "mass_sum": float(np.sum(masses) - 1.0),
                        "minimum_mass": float(np.min(masses)),
                        "variance": variance,
                        "minimizer_count_sum": int(np.sum(count_array[position]) - 3),
                    },
                }
        results[str(m)] = best
    return {"seed": seed, "samples_per_support_size": samples, "results": results}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("exact", "heuristic"), required=True)
    parser.add_argument("--samples", type=int, default=20000)
    parser.add_argument("--seed", type=int, default=20260812)
    args = parser.parse_args()
    payload = exact_witnesses() if args.mode == "exact" else heuristic_search(args.samples, args.seed)
    print(json.dumps(payload, indent=2, default=_jsonable, sort_keys=True))


if __name__ == "__main__":
    main()
