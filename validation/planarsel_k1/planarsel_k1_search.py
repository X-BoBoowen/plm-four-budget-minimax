"""Minimal exact/heuristic utilities for the frozen PLANARSEL-K1 falsifier."""

from fractions import Fraction as F


def enumerate_counts(n):
    if not isinstance(n, int) or n < 1:
        raise ValueError("n must be a positive integer")
    return [(k0, k1, n - k0 - k1)
            for k0 in range(n + 1)
            for k1 in range(n - k0 + 1)]


def edge_mass_covariance(p):
    p0, p1, p2 = p
    if p0 + p1 + p2 != 1:
        raise ValueError("masses must sum to one")
    return ((p1 * (1 - p1), -p1 * p2),
            (-p1 * p2, p2 * (1 - p2)))


def is_psd2(a):
    return (a[0][1] == a[1][0]
            and a[0][0] >= 0
            and a[1][1] >= 0
            and a[0][0] * a[1][1] - a[0][1] * a[1][0] >= 0)


def _trace_product(a, b):
    return (a[0][0] * b[0][0] + a[0][1] * b[1][0]
            + a[1][0] * b[0][1] + a[1][1] * b[1][1])


def _outer(x, y):
    return ((x[0] * y[0], x[0] * y[1]),
            (x[1] * y[0], x[1] * y[1]))


def _add(a, b):
    return ((a[0][0] + b[0][0], a[0][1] + b[0][1]),
            (a[1][0] + b[1][0], a[1][1] + b[1][1]))


def _scale(c, a):
    return ((c * a[0][0], c * a[0][1]),
            (c * a[1][0], c * a[1][1]))


def _sub(a, b):
    return _add(a, _scale(-1, b))


def count_error(p, count, n):
    return (F(count[1], n) - p[1], F(count[2], n) - p[2])


def verify_cd_certificate(p, n, alpha, c):
    counts = set(enumerate_counts(n))
    p_valid = all(x >= 0 for x in p) and sum(p, F(0)) == 1
    count_valid = all(k in counts for k in alpha)
    coefficient_valid = all(w >= 0 for w in alpha.values())
    weight_sum = sum(alpha.values(), F(0))
    s = ((F(0), F(0)), (F(0), F(0)))
    if count_valid:
        for k, w in alpha.items():
            d = count_error(p, k, n)
            s = _add(s, _scale(w, _outer(d, d)))
    m = edge_mass_covariance(p)
    slack = _sub(_scale(c, m), s)
    slack_psd = is_psd2(slack)
    return {
        "valid": (p_valid and count_valid and coefficient_valid
                  and weight_sum == 1 and slack_psd),
        "p_valid": p_valid,
        "count_valid": count_valid,
        "coefficient_valid": coefficient_valid,
        "weight_sum_residual": weight_sum - 1,
        "moment_matrix": s,
        "slack_matrix": slack,
        "slack_diagonals": (slack[0][0], slack[1][1]),
        "slack_determinant": (slack[0][0] * slack[1][1]
                              - slack[0][1] * slack[1][0]),
        "slack_psd": slack_psd,
        "evidence": "EXACT_RATIONAL",
    }


def _solve_square_fraction(matrix, rhs):
    a = [list(row) + [rhs[i]] for i, row in enumerate(matrix)]
    size = len(a)
    for col in range(size):
        pivot = next((row for row in range(col, size) if a[row][col]), None)
        if pivot is None:
            return None
        a[col], a[pivot] = a[pivot], a[col]
        scale = a[col][col]
        a[col] = [x / scale for x in a[col]]
        for row in range(size):
            if row == col:
                continue
            scale = a[row][col]
            if scale:
                a[row] = [a[row][j] - scale * a[col][j]
                          for j in range(size + 1)]
    return [a[i][-1] for i in range(size)]


def find_exact_equality_basis(p, n, c):
    """Return the first nonnegative four-vector exact equality certificate."""
    import itertools

    m = edge_mass_covariance(p)
    target = (F(1), c * m[0][0], c * m[0][1], c * m[1][1])
    counts = enumerate_counts(n)
    columns = {}
    for k in counts:
        d = count_error(p, k, n)
        columns[k] = (F(1), d[0] * d[0], d[0] * d[1], d[1] * d[1])
    for basis in itertools.combinations(counts, 4):
        matrix = [[columns[k][row] for k in basis] for row in range(4)]
        weights = _solve_square_fraction(matrix, target)
        if weights is not None and all(w >= 0 for w in weights):
            return {k: w for k, w in zip(basis, weights) if w}
    return None


def half_population_certificate(p, n):
    """Exact multivariate-hypergeometric CD certificate when 2n*p is integral."""
    import math

    population = []
    for mass in p:
        count = 2 * n * mass
        if count.denominator != 1 or count < 0:
            raise ValueError("each 2*n*p_i must be a nonnegative integer")
        population.append(count.numerator)
    if sum(population) != 2 * n:
        raise ValueError("population counts must sum to 2*n")
    denominator = math.comb(2 * n, n)
    alpha = {}
    for k in enumerate_counts(n):
        if all(k[i] <= population[i] for i in range(3)):
            numerator = math.prod(math.comb(population[i], k[i])
                                  for i in range(3))
            if numerator:
                alpha[k] = F(numerator, denominator)
    return alpha


def exact_falsifier_residual(p, G, n):
    m = edge_mass_covariance(p)
    g_psd = is_psd2(G)
    trace_gm = _trace_product(G, m)
    all_values = []
    for k in enumerate_counts(n):
        d = count_error(p, k, n)
        value = d[0] * (G[0][0] * d[0] + G[0][1] * d[1])
        value += d[1] * (G[1][0] * d[0] + G[1][1] * d[1])
        all_values.append((k, value))
    minimum = min(v for _, v in all_values)
    active = [k for k, v in all_values if v == minimum]
    target = trace_gm / (2 * n - 1)
    return {
        "n": n,
        "p": p,
        "G": G,
        "G_psd": g_psd,
        "trace_GM": trace_gm,
        "all_values": all_values,
        "active_counts": active,
        "minimum": minimum,
        "target": target,
        "slack": minimum - target,
        "normalized_value": minimum / trace_gm if trace_gm else None,
        "evidence": "EXACT_RATIONAL",
    }


def float_falsifier_residual(p, G, n):
    p0, p1, p2 = p
    m = ((p1 * (1 - p1), -p1 * p2),
         (-p1 * p2, p2 * (1 - p2)))
    trace_gm = _trace_product(G, m)
    values = []
    for k in enumerate_counts(n):
        d0 = k[1] / n - p1
        d1 = k[2] / n - p2
        value = d0 * (G[0][0] * d0 + G[0][1] * d1)
        value += d1 * (G[1][0] * d0 + G[1][1] * d1)
        values.append((k, value))
    minimum = min(v for _, v in values)
    target = trace_gm / (2 * n - 1)
    return {
        "n": n,
        "p": p,
        "G": G,
        "trace_GM": trace_gm,
        "minimum": minimum,
        "target": target,
        "slack": minimum - target,
        "normalized_value": minimum / trace_gm if trace_gm else None,
        "active_counts": [k for k, v in values if abs(v - minimum) <= 1e-12],
        "evidence": "HEURISTIC_FLOAT",
    }


def heuristic_primal_minimax(p, n, tolerance=1e-11):
    """Solve the two-dimensional normalized primal by finite geometry.

    This uses floating arithmetic.  Candidate enumeration is complete for the
    lower envelope of finitely many affine functions over the unit disk, but
    the returned evidence remains HEURISTIC_FLOAT until independently
    rationalized.
    """
    import itertools
    import numpy as np

    p = np.asarray(p, dtype=float)
    if p.shape != (3,) or np.min(p) <= 0 or abs(np.sum(p) - 1) > 1e-10:
        raise ValueError("heuristic primal requires an interior mass vector")
    m3 = np.diag(p) - np.outer(p, p)
    m = m3[1:, 1:]
    ew, ev = np.linalg.eigh(m)
    if np.min(ew) <= 0:
        raise ValueError("mass covariance is not positive definite")
    w = (ev * (1.0 / np.sqrt(ew))) @ ev.T

    counts = enumerate_counts(n)
    planes = []
    b_mats = []
    for k in counts:
        d = np.array([k[1] / n - p[1], k[2] / n - p[2]])
        b = w @ np.outer(d, d) @ w
        b = (b + b.T) / 2
        b_mats.append(b)
        planes.append(np.array([(b[0, 0] + b[1, 1]) / 2,
                                (b[0, 0] - b[1, 1]) / 2,
                                b[0, 1]]))
    planes = np.asarray(planes)
    slopes = planes[:, 1:]
    intercepts = planes[:, 0]

    candidates = [np.zeros(2)]
    for s in slopes:
        norm = np.linalg.norm(s)
        if norm > tolerance:
            candidates.append(s / norm)

    for i, j in itertools.combinations(range(len(counts)), 2):
        d = slopes[i] - slopes[j]
        rhs = intercepts[j] - intercepts[i]
        dd = float(d @ d)
        if dd <= tolerance ** 2:
            continue
        foot = (rhs / dd) * d
        rem = 1.0 - float(foot @ foot)
        if rem >= -100 * tolerance:
            rem = max(rem, 0.0)
            tangent = np.array([-d[1], d[0]]) / np.sqrt(dd)
            off = np.sqrt(rem) * tangent
            candidates.append(foot + off)
            candidates.append(foot - off)

    for i, j, k in itertools.combinations(range(len(counts)), 3):
        a = np.vstack((slopes[i] - slopes[j], slopes[i] - slopes[k]))
        rhs = np.array([intercepts[j] - intercepts[i],
                        intercepts[k] - intercepts[i]])
        det = np.linalg.det(a)
        if abs(det) <= tolerance:
            continue
        x = np.linalg.solve(a, rhs)
        if float(x @ x) <= 1.0 + 100 * tolerance:
            candidates.append(x)

    best_value = -float("inf")
    best_x = None
    best_values = None
    for x in candidates:
        if float(x @ x) > 1.0 + 1e-8:
            continue
        values = intercepts + slopes @ x
        value = float(np.min(values))
        if value > best_value:
            best_value = value
            best_x = x
            best_values = values

    x0, x1 = best_x
    h = np.array([[(1 + x0) / 2, x1 / 2],
                  [x1 / 2, (1 - x0) / 2]])
    g = w @ h @ w
    g = (g + g.T) / 2
    active = [counts[i] for i, value in enumerate(best_values)
              if value <= best_value + 1e-8]
    trace_gm = float(np.trace(g @ m))
    return {
        "n": n,
        "p": tuple(map(float, p)),
        "value": best_value,
        "target": 1.0 / (2 * n - 1),
        "slack": best_value - 1.0 / (2 * n - 1),
        "normalized_G": tuple(tuple(float(v) for v in row) for row in g),
        "H_disk_point": tuple(map(float, best_x)),
        "H_disk_residual": max(0.0, float(best_x @ best_x) - 1.0),
        "trace_GM": trace_gm,
        "G_min_eigenvalue": float(np.min(np.linalg.eigvalsh(g))),
        "active_counts": active,
        "minimum_count_residual": float(np.min(best_values) - best_value),
        "optimizer_candidate_count": len(candidates),
        "evidence": "HEURISTIC_FLOAT",
    }
