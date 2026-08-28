"""Execute the two frozen A0 checks; prints an auditable plain-text summary."""

from fractions import Fraction

import numpy as np

from a0_probe import direct_minimax_sdp, rooted_mass_cap


def add_case(cases, label, raw):
    p = np.asarray(raw, dtype=float)
    p = p / p.sum()
    if np.min(p) <= 0:
        return
    key = tuple(np.round(p, 12))
    if key not in {item[1] for item in cases}:
        cases.append((label, key))


def frozen_cases():
    cases = []
    add_case(cases, "uniform", np.ones(5))
    for delta in [0.005, 0.02, 0.05]:
        add_case(cases, "near_uniform", [0.2 + delta, 0.2 - delta, 0.2, 0.2, 0.2])
    for a in [0.21, 0.25, 0.35, 0.5, 0.7, 0.85, 0.95]:
        add_case(cases, "one_dominant", [a] + [(1 - a) / 4] * 4)
    for e in [0.001, 0.005, 0.02, 0.05, 0.1]:
        add_case(cases, "one_small", [e] + [(1 - e) / 4] * 4)
    for k in [1, 2, 3, 4]:
        for a in [0.12, 0.18, 0.25, 0.32]:
            b = (1 - k * a) / (5 - k) if k < 5 else 0
            if b > 0:
                add_case(cases, "two_level", [a] * k + [b] * (5 - k))
    for ratio in [1.25, 1.5, 2.0, 3.0, 5.0, 10.0]:
        add_case(cases, "geometric", [ratio**j for j in range(5)])
    for base in [8, 12, 16, 20]:
        raw = np.array([1, 2, 3, 4, base], dtype=float)
        add_case(cases, "integer_crossing", raw)
        add_case(cases, "integer_crossing", raw[::-1] + np.array([0, 1, 0, 1, 0]))

    rng = np.random.default_rng(20260813)
    for concentration in [0.15, 0.4, 1.0, 3.0, 10.0]:
        for p in rng.dirichlet(np.full(5, concentration), size=16):
            if np.min(p) >= 1e-5:
                add_case(cases, f"dirichlet_{concentration}", p)
    return cases[:512]


def main():
    cap = rooted_mass_cap(4, Fraction(1, 7))
    print(f"BRIDGE exact rooted mass cap={cap}; uniform three-leaf mass=3/5; all_ten_infeasible={Fraction(3,5)>cap}")
    cases = frozen_cases()
    records = []
    failures = 0
    for label, key in cases:
        p = np.asarray(key, dtype=float)
        result = direct_minimax_sdp(p)
        if result["status"] not in {"optimal", "optimal_inaccurate"}:
            failures += 1
        records.append((result["value"], label, p, result))
    records.sort(key=lambda row: row[0], reverse=True)
    print(f"FALSIFIER instances={len(records)} solver_failures={failures} threshold={1/7:.12f}")
    for value, label, p, result in records[:12]:
        print(
            "TOP",
            f"value={value:.12f}",
            f"gap={value-1/7:+.3e}",
            f"family={label}",
            "p=" + ",".join(f"{x:.9f}" for x in p),
            f"simplex_res={result['simplex_residual']:.2e}",
            f"psd_res={result['psd_residual']:.2e}",
            f"support={result['support_size']}",
            f"status={result['status']}",
        )


if __name__ == "__main__":
    main()

