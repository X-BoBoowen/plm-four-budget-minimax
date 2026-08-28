"""Symbolically replay the three continuum DIMSEL-K0 moment identities."""

from __future__ import annotations

import json

import sympy as sp


def audit_law(p, law):
    edge = sp.Matrix(p[1:])
    moment = sp.zeros(3)
    for count, weight in law:
        error = sp.Matrix([sp.Rational(count[i], 3) - p[i] for i in (1, 2, 3)])
        moment += weight * (error * error.T)
    covariance = sp.diag(*p[1:]) - edge * edge.T
    return {
        "weight_sum_minus_one": str(sp.factor(sum(weight for _, weight in law) - 1)),
        "moment_residuals": [str(sp.factor(value)) for value in moment - covariance / 5],
    }


def main():
    p0, p1, p2, p3 = sp.symbols("p0 p1 p2 p3")
    substitution = {p0: 1 - p1 - p2 - p3}
    p = (p0, p1, p2, p3)
    laws = {
        "dominant": (
            ((3, 0, 0, 0), (9 * p0 - 4) / 5),
            ((2, 1, 0, 0), 9 * p1 / 5),
            ((2, 0, 1, 0), 9 * p2 / 5),
            ((2, 0, 0, 1), 9 * p3 / 5),
        ),
        "balanced": (
            ((0, 0, 3, 0), (6 * p2 - 1) / 10),
            ((0, 1, 1, 1), 3 * p3 / 5),
            ((0, 2, 1, 0), (6 * p1 - 1) / 10),
            ((1, 0, 1, 1), 6 * p3 / 5),
            ((1, 1, 1, 0), (3 * p1 + 3 * p2 - 3 * p3 + 1) / 5),
            ((2, 0, 1, 0), (6 * p0 + 3 * p2 - 2) / 5),
            ((2, 1, 0, 0), (1 - 3 * p2) / 5),
        ),
        "split": (
            ((3, 0, 0, 0), sp.Rational(1, 10)),
            ((2, 1, 0, 0), 3 * (3 * p0 - 1) / 5),
            ((1, 1, 1, 0), 9 * p2 / 5),
            ((1, 1, 0, 1), 9 * p3 / 5),
            ((1, 2, 0, 0), (18 * p1 - 3) / 10),
        ),
    }
    payload = {}
    for name, law in laws.items():
        result = audit_law(p, law)
        payload[name] = {
            key: ([str(sp.factor(sp.sympify(v).subs(substitution))) for v in value]
                  if isinstance(value, list)
                  else str(sp.factor(sp.sympify(value).subs(substitution))))
            for key, value in result.items()
        }
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

