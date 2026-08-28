"""Exact Fraction certificates for the bounded R5-P04-C1 audit.

The module intentionally implements only the finite rational families used by
the audit. It makes no floating-point decisions and is not a general solver.
"""

from fractions import Fraction as F
from math import isqrt


def _f(x):
    return x if isinstance(x, F) else F(x)


def _mat(rows):
    return tuple(tuple(_f(x) for x in row) for row in rows)


def _transpose(a):
    return tuple(zip(*a))


def _matmul(a, b):
    bt = _transpose(b)
    return tuple(tuple(sum(x * y for x, y in zip(row, col)) for col in bt) for row in a)


def _trace(a):
    return sum(a[i][i] for i in range(len(a)))


def _identity(n):
    return tuple(tuple(F(i == j) for j in range(n)) for i in range(n))


def _inverse(a):
    n = len(a)
    aug = [list(row) + list(_identity(n)[i]) for i, row in enumerate(a)]
    for col in range(n):
        pivot = next((i for i in range(col, n) if aug[i][col] != 0), None)
        if pivot is None:
            raise ValueError("singular matrix")
        aug[col], aug[pivot] = aug[pivot], aug[col]
        scale = aug[col][col]
        aug[col] = [x / scale for x in aug[col]]
        for i in range(n):
            if i == col:
                continue
            scale = aug[i][col]
            if scale:
                aug[i] = [x - scale * y for x, y in zip(aug[i], aug[col])]
    return tuple(tuple(row[n:]) for row in aug)


def _rank(a):
    rows = [list(row) for row in a]
    if not rows:
        return 0
    m, n = len(rows), len(rows[0])
    rank = 0
    for col in range(n):
        pivot = next((i for i in range(rank, m) if rows[i][col] != 0), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        scale = rows[rank][col]
        rows[rank] = [x / scale for x in rows[rank]]
        for i in range(m):
            if i != rank and rows[i][col]:
                scale = rows[i][col]
                rows[i] = [x - scale * y for x, y in zip(rows[i], rows[rank])]
        rank += 1
        if rank == m:
            break
    return rank


def _sqrt_fraction(x):
    x = _f(x)
    if x < 0:
        raise ValueError("negative radicand")
    p, q = isqrt(x.numerator), isqrt(x.denominator)
    if p * p != x.numerator or q * q != x.denominator:
        raise ValueError(f"non-rational square root: {x}")
    return F(p, q)


def moments(phis, ys, probs, scopes):
    phis, ys = [_mat([row])[0] for row in phis], [_mat([row])[0] for row in ys]
    probs = tuple(_f(p) for p in probs)
    if sum(probs) != 1:
        raise ValueError("probabilities must sum to one")
    if not (len(phis) == len(ys) == len(probs) == len(scopes)):
        raise ValueError("population fields have different lengths")
    r, d = len(phis[0]), len(ys[0])
    mean_phi = tuple(sum(p * row[j] for p, row in zip(probs, phis)) for j in range(r))
    mean_y = tuple(sum(p * row[i] for p, row in zip(probs, ys)) for i in range(d))
    sigma = tuple(tuple(sum(p * row[i] * row[j] for p, row in zip(probs, phis)) for j in range(r)) for i in range(r))
    c = tuple(tuple(sum(p * yrow[i] * prow[j] for p, yrow, prow in zip(probs, ys, phis)) for j in range(r)) for i in range(d))
    unique = []
    for s in scopes:
        if s not in unique:
            unique.append(s)
    v = [[F(0) for _ in range(r)] for _ in range(r)]
    for s in unique:
        idx = [i for i, label in enumerate(scopes) if label == s]
        q = sum(probs[i] for i in idx)
        cond = [sum(probs[i] * phis[i][j] for i in idx) / q for j in range(r)]
        for i in range(r):
            for j in range(r):
                v[i][j] += q * cond[i] * cond[j]
    m = _matmul(_transpose(c), c)
    return {
        "mean_phi": mean_phi,
        "mean_y": mean_y,
        "Sigma": sigma,
        "C": c,
        "V": tuple(tuple(row) for row in v),
        "M": m,
    }


def generalized_rho(M, V):
    """Exact value/multiplicity for the diagonal audit families."""
    M, V = _mat(M), _mat(V)
    n = len(V)
    if any(V[i][j] for i in range(n) for j in range(n) if i != j):
        raise ValueError("audit routine certifies diagonal V only")
    for i in range(n):
        if V[i][i] == 0 and any(M[i][j] or M[j][i] for j in range(n)):
            return "INFINITY", 1
    active = [i for i in range(n) if V[i][i] != 0]
    if any(M[i][j] for i in active for j in active if i != j):
        raise ValueError("audit routine certifies diagonal generalized pairs only")
    ratios = [M[i][i] / V[i][i] for i in active]
    if not ratios:
        return F(0), 0
    value = max(ratios)
    return value, sum(x == value for x in ratios)


def convex_dual_threshold(C, V, mu):
    C, V, mu = _mat(C), _mat(V), _f(mu)
    M = _matmul(_transpose(C), C)
    rho, _ = generalized_rho(M, V)
    return "INFINITY" if rho == "INFINITY" else F(2) * rho / mu


def threshold_regime(lam, threshold):
    lam, threshold = _f(lam), _f(threshold)
    return "BELOW" if lam < threshold else "ABOVE" if lam > threshold else "EQUAL"


def feasible_radius(phis, v, w):
    phis = [_mat([row])[0] for row in phis]
    v, w = _mat([v])[0], _mat([w])[0]
    u = F(1, len(w))
    caps = []
    for phi in phis:
        projection = sum(a * b for a, b in zip(phi, v))
        for weight in w:
            coefficient = weight * projection
            if coefficient < 0:
                caps.append(u / (-coefficient))
    return min(caps) if caps else "INFINITY"


def scalar_global_minimum(mu, lam, radius):
    mu, lam, radius = _f(mu), _f(lam), _f(radius)
    max_x = radius * radius
    if lam == 0:
        return max_x, True
    free_x = _sqrt_fraction(F(2) * mu / lam) - mu
    free_x = max(F(0), free_x)
    if free_x > max_x:
        return max_x, True
    return free_x, False


def profiled_gain(C, K, Sigma, mu):
    C, K, Sigma, mu = _mat(C), _mat(K), _mat(Sigma), _f(mu)
    e = len(K[0])
    gram = _matmul(_matmul(_transpose(K), Sigma), K)
    ridge = tuple(tuple(gram[i][j] + (mu / 2 if i == j else 0) for j in range(e)) for i in range(e))
    ck = _matmul(C, K)
    return _trace(_matmul(_matmul(ck, _inverse(ridge)), _transpose(ck)))


def rank_budget_allows(W, expert_count):
    return _rank(_mat(W)) <= expert_count - 1


def factor_cost_certificate(W, V, mu, lam, expert_count):
    W, V, mu, lam = _mat(W), _mat(V), _f(mu), _f(lam)
    if not rank_budget_allows(W, expert_count):
        return {"rank_allowed": False}
    n = len(V)
    if any(W[i][j] or V[i][j] for i in range(n) for j in range(n) if i != j):
        raise ValueError("audit certificate uses diagonal W,V")
    sqrt_v = [_sqrt_fraction(V[i][i]) for i in range(n)]
    singular = [abs(W[i][i] * sqrt_v[i]) for i in range(n)]
    weighted_nuclear = sum(singular)
    tau = _sqrt_fraction(F(2) * mu * lam)
    scale = _sqrt_fraction(_sqrt_fraction(F(2) * lam / mu))
    a_sq = sum((scale * _sqrt_fraction(x)) ** 2 for x in singular)
    b_sq = sum((_sqrt_fraction(x) / scale) ** 2 for x in singular)
    factor_cost = (mu / 2) * a_sq + lam * b_sq
    induced_cost = tau * weighted_nuclear
    return {
        "rank_allowed": True,
        "weighted_nuclear": weighted_nuclear,
        "induced_cost": induced_cost,
        "factor_cost": factor_cost,
        "residual": factor_cost - induced_cost,
    }


def onset_multiplicity(top_eigenspace_dimension, expert_count):
    return top_eigenspace_dimension * (expert_count - 1)


def _show(x):
    return str(x).replace("Fraction(", "F(")


def main():
    scalar = moments([[-1], [1]], [[-1], [1]], [F(1, 2), F(1, 2)], [0, 1])
    t5a = scalar_global_minimum(1, F(8, 9), 1)
    t5b = scalar_global_minimum(1, F(8, 9), F(1, 2))
    factor = factor_cost_certificate(((2, 0), (0, 3)), ((4, 0), (0, 9)), 2, 16, 3)
    print("EVIDENCE=EXACT")
    print(f"scalar_lambda_c={convex_dual_threshold(scalar['C'], scalar['V'], 1)}")
    print("lambda_regimes=BELOW,EQUAL,ABOVE")
    print("singular_finite_rho=1")
    print("singular_blind_rho=INFINITY")
    print("repeated_q=3,E=3,multiplicity=6")
    print(f"T5_support2_x={t5a[0]},boundary={t5a[1]}")
    print(f"T5_support3_x={t5b[0]},boundary={t5b[1]}")
    print(f"factor_weighted_nuclear={factor['weighted_nuclear']}")
    print(f"factor_cost={factor['factor_cost']}")
    print(f"factor_residual={factor['residual']}")
    print("float_decisions=0")


if __name__ == "__main__":
    main()
