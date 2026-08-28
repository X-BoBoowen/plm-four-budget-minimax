"""Exact certificate utilities and heuristic-only search helpers for K2."""

from fractions import Fraction as F


def enumerate_counts(n):
    if not isinstance(n, int) or n < 1:
        raise ValueError("n must be a positive integer")
    return [(k0, k1, n - k0 - k1)
            for k0 in range(n + 1)
            for k1 in range(n - k0 + 1)]


def edge_mass_covariance(p):
    if len(p) != 3 or sum(p, F(0)) != 1 or min(p) < 0:
        raise ValueError("p must be a probability vector")
    _, p1, p2 = p
    return ((p1 * (1 - p1), -p1 * p2),
            (-p1 * p2, p2 * (1 - p2)))


def _zero2():
    return ((F(0), F(0)), (F(0), F(0)))


def _add(a, b):
    return ((a[0][0] + b[0][0], a[0][1] + b[0][1]),
            (a[1][0] + b[1][0], a[1][1] + b[1][1]))


def _scale(s, a):
    return ((s * a[0][0], s * a[0][1]),
            (s * a[1][0], s * a[1][1]))


def _sub(a, b):
    return _add(a, _scale(-1, b))


def _outer(x):
    return ((x[0] * x[0], x[0] * x[1]),
            (x[0] * x[1], x[1] * x[1]))


def _trace_product(a, b):
    return (a[0][0] * b[0][0] + a[0][1] * b[1][0]
            + a[1][0] * b[0][1] + a[1][1] * b[1][1])


def is_psd2(a):
    return (a[0][1] == a[1][0]
            and a[0][0] >= 0
            and a[1][1] >= 0
            and a[0][0] * a[1][1] - a[0][1] * a[1][0] >= 0)


def count_error(p, count, n):
    return (F(count[1], n) - p[1], F(count[2], n) - p[2])


def verify_cd_certificate(p, n, alpha, c=None):
    if c is None:
        c = F(1, 2 * n - 1)
    legal = set(enumerate_counts(n))
    p_valid = len(p) == 3 and min(p) >= 0 and sum(p, F(0)) == 1
    count_valid = all(k in legal for k in alpha)
    coefficient_valid = all(w >= 0 for w in alpha.values())
    weight_sum = sum(alpha.values(), F(0))
    moment = _zero2()
    if count_valid:
        for count, weight in alpha.items():
            moment = _add(moment, _scale(weight, _outer(count_error(p, count, n))))
    target = _scale(c, edge_mass_covariance(p)) if p_valid else _zero2()
    slack = _sub(target, moment)
    return {
        "valid": (p_valid and count_valid and coefficient_valid
                  and weight_sum == 1 and is_psd2(slack)),
        "p_valid": p_valid,
        "count_valid": count_valid,
        "coefficient_valid": coefficient_valid,
        "weight_sum_residual": weight_sum - 1,
        "moment_matrix": moment,
        "target_matrix": target,
        "slack_matrix": slack,
        "slack_diagonals": (slack[0][0], slack[1][1]),
        "slack_determinant": slack[0][0] * slack[1][1] - slack[0][1] ** 2,
        "slack_psd": is_psd2(slack),
        "evidence": "EXACT_RATIONAL",
    }


def rare_face_certificate(p, n, allow_dominant_boundary=False):
    if n < 4 or len(p) != 3 or sum(p, F(0)) != 1:
        raise ValueError("rare-face certificate requires n>=4 and normalized p")
    p0, p1, p2 = p
    threshold = F(2 * n - 1, n * n)
    relation = p1 + p2 >= threshold if allow_dominant_boundary else p1 + p2 > threshold
    if not (p0 >= p1 >= p2 > 0 and p2 <= F(1, 2 * n) and relation):
        raise ValueError("mass vector is outside the frozen rare-face hypotheses")
    c = F(1, 2 * n - 1)
    mu = (1 + c) * p1
    x = n * mu
    a = x.numerator // x.denominator
    theta = x - a
    if a + 1 > n:
        raise ArithmeticError("candidate count is not legal")
    counts = ((n - a, a, 0), (n - a - 1, a + 1, 0))
    alpha = {counts[0]: 1 - theta}
    alpha[counts[1]] = alpha.get(counts[1], F(0)) + theta
    alpha = {k: w for k, w in alpha.items() if w}
    audit = verify_cd_certificate(p, n, alpha, c)
    audit.update({
        "n": n,
        "p": p,
        "c": c,
        "mu": mu,
        "mean_q1": sum(F(k[1], n) * w for k, w in alpha.items()),
        "x": x,
        "a": a,
        "theta": theta,
        "counts": counts,
        "weights": (1 - theta, theta),
        "scalar_margin": x * (n - x) - 2 * n * theta * (1 - theta),
        "second_diagonal_margin_formula": p2 * (c - (1 + c) * p2),
    })
    return audit


def half_population_certificate(p, n):
    import math

    population = []
    for mass in p:
        size = 2 * n * mass
        if size.denominator != 1 or size < 0:
            raise ValueError("2*n*p must be an integer vector")
        population.append(size.numerator)
    if sum(population) != 2 * n:
        raise ValueError("population size must be 2*n")
    denominator = math.comb(2 * n, n)
    alpha = {}
    for count in enumerate_counts(n):
        if all(count[i] <= population[i] for i in range(3)):
            numerator = math.prod(math.comb(population[i], count[i])
                                  for i in range(3))
            if numerator:
                alpha[count] = F(numerator, denominator)
    return alpha


def exact_falsifier_residual(p, G, n):
    m = edge_mass_covariance(p)
    trace_gm = _trace_product(G, m)
    values = []
    for count in enumerate_counts(n):
        d0, d1 = count_error(p, count, n)
        value = d0 * (G[0][0] * d0 + G[0][1] * d1)
        value += d1 * (G[1][0] * d0 + G[1][1] * d1)
        values.append((count, value))
    minimum = min(v for _, v in values)
    target = trace_gm / (2 * n - 1)
    slack = minimum - target
    g_psd = is_psd2(G)
    return {
        "n": n,
        "p": p,
        "G": G,
        "G_psd": g_psd,
        "trace_GM": trace_gm,
        "all_values": values,
        "active_counts": [k for k, v in values if v == minimum],
        "minimum": minimum,
        "target": target,
        "slack": slack,
        "is_counterexample": g_psd and trace_gm > 0 and slack > 0,
        "evidence": "EXACT_RATIONAL",
    }


def _solve_square_fraction(matrix, rhs):
    augmented = [list(row) + [rhs[i]] for i, row in enumerate(matrix)]
    size = len(augmented)
    for column in range(size):
        pivot = next((row for row in range(column, size)
                      if augmented[row][column] != 0), None)
        if pivot is None:
            return None
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        scale = augmented[column][column]
        augmented[column] = [value / scale for value in augmented[column]]
        for row in range(size):
            if row == column:
                continue
            scale = augmented[row][column]
            if scale:
                augmented[row] = [augmented[row][j] - scale * augmented[column][j]
                                  for j in range(size + 1)]
    return [augmented[i][-1] for i in range(size)]


def find_exact_equality_bases(p, n, limit=None):
    """Enumerate nonnegative four-count laws with S=cM at one rational p.

    This is a pointwise exact extractor.  It does not certify a continuous
    atlas or a sign region around p.
    """
    import itertools

    c = F(1, 2 * n - 1)
    m = edge_mass_covariance(p)
    target = (F(1), c * m[0][0], c * m[0][1], c * m[1][1])
    counts = enumerate_counts(n)
    columns = {}
    for count in counts:
        d0, d1 = count_error(p, count, n)
        columns[count] = (F(1), d0 * d0, d0 * d1, d1 * d1)
    answers = []
    for basis in itertools.combinations(counts, 4):
        matrix = [[columns[count][row] for count in basis] for row in range(4)]
        weights = _solve_square_fraction(matrix, target)
        if weights is None or any(weight < 0 for weight in weights):
            continue
        alpha = {count: weight for count, weight in zip(basis, weights) if weight}
        if verify_cd_certificate(p, n, alpha, c)["valid"]:
            answers.append(alpha)
            if limit is not None and len(answers) >= limit:
                break
    return answers


def n4_core_certificate(p):
    """Exact single-cell equality certificate on the ordered n=4 core."""
    if len(p) != 3 or sum(p, F(0)) != 1:
        raise ValueError("p must be normalized")
    p0, u, v = p
    if not (p0 >= u >= v >= F(1, 8)):
        raise ValueError("p is outside the ordered n=4 core")
    denominator = 8 * u - 5
    if denominator == 0:
        raise ArithmeticError("unexpected singular coefficient denominator")
    weights = (
        (8 * u - 1) * (16 * u - 7) / (21 * denominator),
        -16 * v * (8 * v - 1) / (7 * denominator),
        16 * v * (8 * u + 16 * v - 9) / (7 * denominator),
        -16 * (8 * u * u + 24 * u * v - 15 * u
               + 24 * v * v - 24 * v + 7) / (21 * denominator),
    )
    counts = ((0, 4, 0), (1, 1, 2), (2, 1, 1), (3, 1, 0))
    alpha = {count: weight for count, weight in zip(counts, weights) if weight}
    audit = verify_cd_certificate(p, 4, alpha, F(1, 7))
    if not audit["valid"]:
        raise ArithmeticError("formula failed exact CD verification")
    return alpha


def adversarial_mass_frame(n):
    """Deterministic rational masses for the frozen n=4,...,20 falsifier."""
    if n < 4:
        raise ValueError("extended frame starts at n=4")
    masses = set()

    def add(p1, p2):
        p0 = 1 - p1 - p2
        if p0 >= p1 >= p2 > 0:
            masses.add((p0, p1, p2))

    add(F(1, 3), F(1, 3))
    rare = F(1, 2 * n)
    upper = (1 - rare) / 2
    for t in (F(0), F(1, 4), F(1, 2), F(3, 4), F(1)):
        add(rare + t * (upper - rare), rare)
    delta = F(1, 100 * n * n)
    for p2 in (rare - delta, rare + delta):
        add(F(1, 3), p2)
        add((1 - p2) / 2, p2)

    dominant = F(2 * n - 1, n * n)
    for t in (F(1, 3), F(2, 5), F(1, 2)):
        p2 = dominant * (1 - t)
        p1 = dominant * t
        if p1 < p2:
            p1, p2 = p2, p1
        add(p1, p2)
        add(p1 + delta, p2)
        if p1 > p2 + delta:
            add(p1 - delta, p2)

    for denominator in (n, 2 * n):
        for j in range(1, min(denominator // 3 + 1, 6)):
            p2 = F(j, denominator)
            for offset in (-delta, F(0), delta):
                q2 = p2 + offset
                add(F(1, 3), q2)
                add((1 - q2) / 2, q2)

    # Reproducible interior rationals; no pseudorandom state is hidden.
    denominator = 97 * n + 13
    for seed in range(8):
        raw2 = max(1, denominator // (2 * n) + 3 * seed)
        raw1 = max(raw2, denominator // 3 + 5 * seed)
        if 2 * raw1 + raw2 > denominator:
            raw1 = (denominator - raw2) // 2
        add(F(raw1, denominator), F(raw2, denominator))
    return sorted(masses, reverse=True)


def rational_geometry_frame():
    """Exact PSD rank-one and anisotropic full-rank 2x2 geometries."""
    geometries = set()
    directions = {(1, 0), (0, 1), (1, 1), (1, -1)}
    for k in range(2, 9):
        directions.update({(1, k), (1, -k), (k, 1), (k, -1)})
    for a, b in directions:
        base = ((F(a * a), F(a * b)), (F(a * b), F(b * b)))
        geometries.add(base)
        for epsilon in (F(1), F(1, 10), F(1, 100)):
            geometries.add(((base[0][0] + epsilon, base[0][1]),
                            (base[1][0], base[1][1] + epsilon)))
    for ratio in (F(1), F(10), F(100), F(1, 10), F(1, 100)):
        geometries.add(((ratio, F(0)), (F(0), F(1))))
    return sorted(geometries)
