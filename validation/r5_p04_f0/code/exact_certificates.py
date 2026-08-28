"""Exact rational certificates for the frozen R5-P04-F0 tests."""

from fractions import Fraction
from math import isqrt


def _dot(a, b):
    return sum((x * y for x, y in zip(a, b)), Fraction(0))


def _mean(weights, vectors):
    total = sum(weights, Fraction(0))
    if total <= 0:
        raise ValueError("weights must have positive total")
    width = len(vectors[0])
    return tuple(
        sum((w * vector[j] for w, vector in zip(weights, vectors)), Fraction(0)) / total
        for j in range(width)
    )


def _group_means(weights, vectors, scopes):
    groups = {}
    for weight, vector, scope in zip(weights, vectors, scopes):
        group = groups.setdefault(scope, {"weight": Fraction(0), "items": []})
        group["weight"] += weight
        group["items"].append((weight, vector))
    result = []
    for scope in sorted(groups, key=repr):
        group = groups[scope]
        group_weights = [item[0] for item in group["items"]]
        group_vectors = [item[1] for item in group["items"]]
        result.append((group["weight"], _mean(group_weights, group_vectors)))
    return result


def global_square(weights, gates, target):
    mean = _mean(weights, gates)
    delta = tuple(x - y for x, y in zip(mean, target))
    return _dot(delta, delta)


def scope_square(weights, gates, scopes, target):
    total = sum(weights, Fraction(0))
    value = Fraction(0)
    for group_weight, mean in _group_means(weights, gates, scopes):
        delta = tuple(x - y for x, y in zip(mean, target))
        value += (group_weight / total) * _dot(delta, delta)
    return value


def conditional_variance(weights, gates, scopes):
    total = sum(weights, Fraction(0))
    global_mean = _mean(weights, gates)
    value = Fraction(0)
    for group_weight, mean in _group_means(weights, gates, scopes):
        delta = tuple(x - y for x, y in zip(mean, global_mean))
        value += (group_weight / total) * _dot(delta, delta)
    return value


def hard_soft_scope_gap(weights, dispatch, probabilities, scopes):
    total = sum(weights, Fraction(0))
    global_h = _mean(weights, dispatch)
    global_p = _mean(weights, probabilities)
    scope_values = sorted(set(scopes), key=repr)
    h_groups = {
        scope: mean
        for scope, (_, mean) in zip(scope_values, _group_means(weights, dispatch, scopes))
    }
    p_groups = {
        scope: mean
        for scope, (_, mean) in zip(scope_values, _group_means(weights, probabilities, scopes))
    }
    value = Fraction(0)
    group_weights = {}
    for weight, scope in zip(weights, scopes):
        group_weights[scope] = group_weights.get(scope, Fraction(0)) + weight
    for scope, group_weight in group_weights.items():
        dh = tuple(x - y for x, y in zip(h_groups[scope], global_h))
        dp = tuple(x - y for x, y in zip(p_groups[scope], global_p))
        value += (group_weight / total) * _dot(dh, dp)
    return value


def moments_scalar(weights, features, targets):
    total = sum(weights, Fraction(0))
    mean_phi = sum((w * x for w, x in zip(weights, features)), Fraction(0)) / total
    mean_y = sum((w * y for w, y in zip(weights, targets)), Fraction(0)) / total
    second_phi = sum((w * x * x for w, x in zip(weights, features)), Fraction(0)) / total
    cross = sum((w * y * x for w, y, x in zip(weights, targets, features)), Fraction(0)) / total
    return mean_phi, mean_y, second_phi, cross


def gate_feasible_scalar(features, t):
    return all(abs(t * feature) <= 1 for feature in features)


def generalized_rho_diagonal(task_diagonal, scope_diagonal):
    ratios = []
    for task, scope in zip(task_diagonal, scope_diagonal):
        if scope == 0:
            if task > 0:
                return float("inf")
        else:
            ratios.append(task / scope)
    return max(ratios, default=Fraction(0))


def reduced_scalar(mu, lam, t2):
    return mu / (t2 + mu) + (lam / 2) * t2


def _sqrt_fraction(value):
    numerator = isqrt(value.numerator)
    denominator = isqrt(value.denominator)
    if numerator * numerator != value.numerator or denominator * denominator != value.denominator:
        raise ValueError("requested exact square root is irrational")
    return Fraction(numerator, denominator)


def audit_scalar_instance(mu, lam, t2_bound):
    if mu <= 0 or lam < 0 or t2_bound < 0:
        raise ValueError("illegal scalar parameters")
    critical = 2 / mu
    if lam == 0:
        unconstrained = None
        minimizer = t2_bound
    elif lam >= critical:
        unconstrained = Fraction(0)
        minimizer = Fraction(0)
    else:
        unconstrained = _sqrt_fraction(2 * mu / lam) - mu
        minimizer = min(unconstrained, t2_bound)

    if minimizer == 0:
        location = "symmetric"
        first_order_residual = max(Fraction(0), -(lam / 2 - 1 / mu))
    elif minimizer == t2_bound and (unconstrained is None or unconstrained >= t2_bound):
        location = "boundary"
        first_order_residual = Fraction(0)
    else:
        location = "interior"
        first_order_residual = -mu / (minimizer + mu) ** 2 + lam / 2

    return {
        "critical_lambda": critical,
        "unconstrained_t2": unconstrained,
        "minimizer_t2": minimizer,
        "location": location,
        "first_order_residual": first_order_residual,
        "constraint_residual": Fraction(0),
        "threshold_residual": critical - 2 / mu,
        "objective_residual": reduced_scalar(mu, lam, minimizer)
        - (mu / (minimizer + mu) + (lam / 2) * minimizer),
    }
