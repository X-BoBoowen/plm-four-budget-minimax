"""Implementation-independent rational replication for DIMSEL-INVEST-A0.

This module deliberately does not import or call any DIMSEL-K0 code.
"""

from __future__ import annotations

from fractions import Fraction as F


def all_counts(total: int, categories: int):
    out = []

    def visit(prefix, remaining):
        if len(prefix) == categories - 1:
            out.append(tuple(prefix + [remaining]))
            return
        for value in range(remaining + 1):
            visit(prefix + [value], remaining - value)

    visit([], total)
    return tuple(out)


def chart_certificate(p):
    p0, p1, p2, p3 = map(F, p)
    if p0 < p1 or p1 < p2 or p2 < p3 or p3 <= 0 or sum(p) != 1:
        raise ValueError("masses must be positive, ordered, and sum to one")
    if p0 >= F(4, 9):
        return "dominant", (
            ((3, 0, 0, 0), (9 * p0 - 4) / 5),
            ((2, 1, 0, 0), 9 * p1 / 5),
            ((2, 0, 1, 0), 9 * p2 / 5),
            ((2, 0, 0, 1), 9 * p3 / 5),
        )
    if p2 >= F(1, 6):
        return "balanced", (
            ((0, 0, 3, 0), (6 * p2 - 1) / 10),
            ((0, 1, 1, 1), 3 * p3 / 5),
            ((0, 2, 1, 0), (6 * p1 - 1) / 10),
            ((1, 0, 1, 1), 6 * p3 / 5),
            ((1, 1, 1, 0), (3 * p1 + 3 * p2 - 3 * p3 + 1) / 5),
            ((2, 0, 1, 0), (6 * p0 + 3 * p2 - 2) / 5),
            ((2, 1, 0, 0), (1 - 3 * p2) / 5),
        )
    return "split", (
        ((3, 0, 0, 0), F(1, 10)),
        ((2, 1, 0, 0), 3 * (3 * p0 - 1) / 5),
        ((1, 1, 1, 0), 9 * p2 / 5),
        ((1, 1, 0, 1), 9 * p3 / 5),
        ((1, 2, 0, 0), (18 * p1 - 3) / 10),
    )


def check_chart(p, law):
    p = tuple(map(F, p))
    edge = p[1:]
    moment = [[F(0) for _ in range(3)] for _ in range(3)]
    for count, weight in law:
        error = tuple(F(count[i], 3) - edge[i - 1] for i in (1, 2, 3))
        for i in range(3):
            for j in range(3):
                moment[i][j] += weight * error[i] * error[j]
    target = [[(edge[i] if i == j else F(0)) - edge[i] * edge[j]
               for j in range(3)] for i in range(3)]
    residual = tuple(tuple(moment[i][j] - target[i][j] / 5 for j in range(3))
                     for i in range(3))
    return {
        "weight_sum": sum(weight for _, weight in law),
        "minimum_weight": min(weight for _, weight in law),
        "moment_residual": residual,
    }


def _determinant(matrix):
    if not matrix:
        return F(1)
    if len(matrix) == 1:
        return matrix[0][0]
    return sum(((-1) ** j) * matrix[0][j] * _determinant(
        tuple(tuple(row[k] for k in range(len(matrix)) if k != j)
              for row in matrix[1:])) for j in range(len(matrix)))


def leading_principal_minors(matrix):
    matrix = tuple(tuple(map(F, row)) for row in matrix)
    return tuple(_determinant(tuple(tuple(matrix[i][j] for j in range(k))
                                    for i in range(k)))
                 for k in range(1, len(matrix) + 1))


def _quadratic(vector, matrix):
    return sum(vector[i] * matrix[i][j] * vector[j]
               for i in range(len(vector)) for j in range(len(vector)))


def asymmetric_witness():
    p = (F(31, 50), F(3, 20), F(13, 100), F(1, 10))
    gram = (
        (F(93, 25), F(1, 5), F(9, 25)),
        (F(1, 5), F(69, 22), F(17, 20)),
        (F(9, 25), F(17, 20), F(987, 400)),
    )
    losses = []
    for count in all_counts(3, 4):
        error = tuple(F(count[i], 3) - p[i] for i in (1, 2, 3))
        losses.append((count, _quadratic(error, gram)))
    edge = p[1:]
    covariance = tuple(tuple((edge[i] if i == j else F(0)) - edge[i] * edge[j]
                              for j in range(3)) for i in range(3))
    variance = sum(gram[i][j] * covariance[j][i]
                   for i in range(3) for j in range(3))
    numerator = min(loss for _, loss in losses)
    return {
        "p": p,
        "gram": gram,
        "losses": tuple(losses),
        "numerator": numerator,
        "variance": variance,
        "ratio": numerator / variance,
    }

