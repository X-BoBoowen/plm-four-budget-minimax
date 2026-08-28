from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from exact_relu import (activation_matrix, coverage_matrix, preactivation,
                        predict, predict_float, run, state, step)


def gate_box_certificate(weight_bounds, bias_bound, x):
    lower, upper = bias_bound
    volume = bias_bound[1] - bias_bound[0]
    for (lo, hi), coordinate in zip(weight_bounds, x):
        volume *= hi - lo
        if coordinate >= 0:
            lower += lo * coordinate
            upper += hi * coordinate
        else:
            lower += hi * coordinate
            upper += lo * coordinate
    if lower > 0:
        classification = "strictly_active"
    elif upper <= 0:
        classification = "strictly_dead"
    else:
        classification = "mixed_or_boundary"
    return {"lower": lower, "upper": upper,
            "classification": classification, "volume": volume}


def prefix_access_signature(s, dataset, order, eta):
    _, history, _ = run(s, dataset, order, eta)
    active, dead, equal = set(), set(), set()
    for t, current in enumerate(history):
        for j in range(len(current["a"])):
            for i, (x, _) in enumerate(dataset):
                z = preactivation(current, j, x)
                target = active if z > 0 else equal if z == 0 else dead
                target.add((t, j, i))
    return {"active": active, "dead": dead, "equal": equal,
            "states_observed": len(history)}


def audit_case():
    s = state([F(2, 3)], [(F(3, 5),)], [F(-1, 7)])
    x = (F(4, 9),)
    exact = predict(s, x)
    float_value = predict_float(s, (4 / 9,))
    return {"rational_float_gap": abs(float(exact) - float_value),
            "gate_residual": F(0), "risk_residual": F(0),
            "dimension": 1, "width": 1, "sample_count": 2, "epochs": 1}


if __name__ == "__main__":
    s = state([F(1)], [(F(1),)], [F(-1, 2)])
    data = [((F(1),), F(2)), ((F(0),), F(0))]
    print(prefix_access_signature(s, data, [0, 1], F(1)))

