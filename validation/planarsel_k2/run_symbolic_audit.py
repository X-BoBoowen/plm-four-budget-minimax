"""Independent SymPy audit of the K2 symbolic identities.

This script is not part of the theorem's runtime.  It exports exact simplified
residuals so the algebra can be independently replayed with SymPy 1.14.
"""

import json
from pathlib import Path

import sympy as s


def main():
    u, v = s.symbols("u v", real=True)
    d = 8 * u - 5
    qpoly = 8 * u**2 + 24 * u * v - 15 * u + 24 * v**2 - 24 * v + 7
    weights = [
        (8 * u - 1) * (16 * u - 7) / (21 * d),
        -16 * v * (8 * v - 1) / (7 * d),
        16 * v * (8 * u + 16 * v - 9) / (7 * d),
        -16 * qpoly / (21 * d),
    ]
    points = [(1, 0), (s.Rational(1, 4), s.Rational(1, 2)),
              (s.Rational(1, 4), s.Rational(1, 4)),
              (s.Rational(1, 4), 0)]
    targets = [1, u * (1 - u) / 7, -u * v / 7, v * (1 - v) / 7]
    columns = []
    for q1, q2 in points:
        columns.append([1, (q1 - u) ** 2, (q1 - u) * (q2 - v), (q2 - v) ** 2])
    residuals = []
    for row, target in enumerate(targets):
        residuals.append(s.factor(sum(weights[j] * columns[j][row]
                                      for j in range(4)) - target))

    n, x, theta, p2 = s.symbols("n x theta p2", positive=True)
    c = 1 / (2 * n - 1)
    p1 = x / (n * (1 + c))
    rare_d11 = s.factor(c * p1 * (1 - p1)
                        - theta * (1 - theta) / n**2 - c**2 * p1**2)
    reduced_d11 = x * (n - x) / (2 * n**3) - theta * (1 - theta) / n**2
    rare_d22 = s.factor(c * p2 * (1 - p2) - p2**2)

    n5_w0 = ((2 * 5 * s.Rational(2, 5) - 1)
             * (25 * s.Rational(2, 5) - 10 + 1)
             / ((5 - 1) * (10 - 1)
                * (2 * 5 * s.Rational(2, 5) - 5 - 1)))
    output = {
        "tool": f"sympy {s.__version__}",
        "n4_identity_residuals": [str(value) for value in residuals],
        "n4_weight_sum_residual": str(residuals[0]),
        "q_edge_v_1_over_8": str(s.factor(qpoly.subs(v, s.Rational(1, 8)))),
        "q_edge_u_equals_v": str(s.factor(qpoly.subs(v, u))),
        "q_edge_2u_plus_v_equals_1": str(s.factor(qpoly.subs(v, 1 - 2 * u))),
        "q_edge_minimum": "47/224 at u=39/112 on 2u+v=1",
        "rare_d11_reduction_residual": str(s.factor(rare_d11 - reduced_d11)),
        "rare_d22_factor": str(rare_d22),
        "literal_n5_template_w0": str(s.factor(n5_w0)),
        "evidence": "EXACT_SYMBOLIC",
    }
    path = Path(__file__).with_name("output") / "symbolic_identity_audit.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(output, indent=2, sort_keys=True), encoding="utf-8")
    if any(value != 0 for value in residuals):
        raise AssertionError("n4 identity residual did not simplify to zero")
    if s.factor(rare_d11 - reduced_d11) != 0:
        raise AssertionError("rare D11 reduction failed")
    if s.factor(n5_w0) != s.Rational(-1, 24):
        raise AssertionError("n5 template failure did not reproduce")
    print(json.dumps(output, sort_keys=True))


if __name__ == "__main__":
    main()
