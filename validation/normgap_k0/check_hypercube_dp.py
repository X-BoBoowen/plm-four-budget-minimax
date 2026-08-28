"""Finite checks for the NORMGAP-K0 projection-state dynamic program.

These checks are sanity evidence only.  The general result is proved in
theory/normgap_k0/HYPERCUBE_DP_OR_HARDNESS.md.
"""

from __future__ import annotations

import itertools
import math
import random
from collections import Counter


def signed_sum_counts(weights: tuple[int, ...]) -> Counter[int]:
    counts: Counter[int] = Counter({0: 1})
    for weight in weights:
        nxt: Counter[int] = Counter()
        for total, multiplicity in counts.items():
            nxt[total + weight] += multiplicity
            nxt[total - weight] += multiplicity
        counts = nxt
    return counts


def brute_counts(weights: tuple[int, ...]) -> Counter[int]:
    return Counter(
        sum(sign * weight for sign, weight in zip(signs, weights))
        for signs in itertools.product((-1, 1), repeat=len(weights))
    )


def partition_from_counts(weights: tuple[int, ...], penalty: float) -> float:
    return sum(
        multiplicity * math.exp(-penalty * total * total)
        for total, multiplicity in signed_sum_counts(weights).items()
    )


def brute_partition(weights: tuple[int, ...], penalty: float) -> float:
    return sum(
        math.exp(-penalty * sum(s * w for s, w in zip(signs, weights)) ** 2)
        for signs in itertools.product((-1, 1), repeat=len(weights))
    )


def branch_probability(
    weights: tuple[int, ...], penalty: float, prefix_sum: int, index: int
) -> float:
    suffix = signed_sum_counts(weights[index + 1 :])
    branch_weights = []
    for sign in (-1, 1):
        branch_weights.append(
            sum(
                count
                * math.exp(
                    -penalty
                    * (prefix_sum + sign * weights[index] + suffix_sum) ** 2
                )
                for suffix_sum, count in suffix.items()
            )
        )
    return branch_weights[1] / sum(branch_weights)


def test_counts_cover_signed_and_zero_weights() -> None:
    for weights in ((3, -2, 0, 1), (0, 0), (-4,), (1, 2, 3, 4)):
        assert signed_sum_counts(weights) == brute_counts(weights)
        assert sum(signed_sum_counts(weights).values()) == 2 ** len(weights)


def test_partition_matches_enumeration() -> None:
    for weights in ((3, -2, 0, 1), (1, 1, 2), (2, 5, 7)):
        for penalty in (0.125, 1.0, 7.5):
            got = partition_from_counts(weights, penalty)
            want = brute_partition(weights, penalty)
            assert math.isclose(got, want, rel_tol=1e-13, abs_tol=1e-13)


def test_conditionals_match_enumeration() -> None:
    weights = (3, -2, 0, 1)
    penalty = 1.25
    for index in range(len(weights)):
        for prefix in itertools.product((-1, 1), repeat=index):
            prefix_sum = sum(s * w for s, w in zip(prefix, weights))
            got = branch_probability(weights, penalty, prefix_sum, index)
            totals = []
            for branch in (-1, 1):
                total = 0.0
                for suffix in itertools.product(
                    (-1, 1), repeat=len(weights) - index - 1
                ):
                    signed_total = (
                        prefix_sum
                        + branch * weights[index]
                        + sum(
                            s * w
                            for s, w in zip(suffix, weights[index + 1 :])
                        )
                    )
                    total += math.exp(-penalty * signed_total * signed_total)
                totals.append(total)
            want = totals[1] / sum(totals)
            assert math.isclose(got, want, rel_tol=1e-13, abs_tol=1e-13)


def test_random_small_instances() -> None:
    rng = random.Random(20260812)
    for _ in range(100):
        weights = tuple(rng.randint(-4, 4) for _ in range(rng.randint(0, 8)))
        assert signed_sum_counts(weights) == brute_counts(weights)


if __name__ == "__main__":
    tests = (
        test_counts_cover_signed_and_zero_weights,
        test_partition_matches_enumeration,
        test_conditionals_match_enumeration,
        test_random_small_instances,
    )
    for test in tests:
        test()
        print(f"PASS {test.__name__}")
    print(f"PASS total={len(tests)}")
