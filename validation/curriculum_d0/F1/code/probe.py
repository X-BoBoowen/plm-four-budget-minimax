from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from exact_relu import (coverage_matrix, flatten, predict, predict_float, run,
                        state, step, vector_sub)


def swap_decomposition(s, sample_i, sample_j, eta, fixed_gates_i, fixed_gates_j):
    actual_ij = step(step(s, *sample_i, eta)[0], *sample_j, eta)[0]
    actual_ji = step(step(s, *sample_j, eta)[0], *sample_i, eta)[0]
    fixed_ij = step(step(s, *sample_i, eta, forced_gates=fixed_gates_i)[0],
                    *sample_j, eta, forced_gates=fixed_gates_j)[0]
    fixed_ji = step(step(s, *sample_j, eta, forced_gates=fixed_gates_j)[0],
                    *sample_i, eta, forced_gates=fixed_gates_i)[0]
    actual = vector_sub(flatten(actual_ij), flatten(actual_ji))
    fixed = vector_sub(flatten(fixed_ij), flatten(fixed_ji))
    event = vector_sub(actual, fixed)
    identity_residual = tuple(actual[k] - fixed[k] - event[k]
                              for k in range(len(actual)))
    return {"actual_swap": actual, "fixed_cell_swap": fixed,
            "gate_event_residual": event,
            "identity_residual": identity_residual}


def finite_audit():
    s = state([F(1)], [(F(1),)], [F(0)])
    data = [((F(1),), F(0)), ((F(-1),), F(1))]
    cert = swap_decomposition(s, data[0], data[1], F(1, 2), (1,), (0,))
    return {"identity_residual": cert["identity_residual"],
            "actual_nonzero": any(cert["actual_swap"]),
            "fixed_nonzero": any(cert["fixed_cell_swap"]),
            "event_nonzero": any(cert["gate_event_residual"])}


if __name__ == "__main__":
    print(finite_audit())
