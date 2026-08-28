from fractions import Fraction as F
import importlib.util
from pathlib import Path


def _geometry():
    path = Path(__file__).with_name("geometry.py")
    spec = importlib.util.spec_from_file_location("symcurr_k1_geometry_control", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _flatten(state):
    values = list(state["a"])
    for weight in state["w"]:
        values.extend(weight)
    values.extend(state["b"])
    return tuple(values)


def _risk(state, sample):
    g = _geometry()
    prediction = sum(g.contribution_vectors(state, (sample,))[j][0]
                     for j in range(len(state["a"])))
    return (prediction - sample[1]) ** 2 / 2


def matched_step_comparison(state, sample, eta, frozen_gates):
    g = _geometry()
    native, _ = g.sample_step(state, sample, eta)
    control, _ = g.sample_step(state, sample, eta, forced_gates=frozen_gates)
    parameter_residual = tuple(left - right for left, right
                               in zip(_flatten(native), _flatten(control)))
    return {"parameter_residual": parameter_residual,
            "risk_residual": _risk(native, sample) - _risk(control, sample)}


def gate_and_specialization_audit(state, data):
    g = _geometry()
    gate_patterns = tuple(tuple(1 if sum(weight[k] * x[k] for k in range(len(x))) + bias > 0
                               else 0 for x, _ in data)
                          for weight, bias in zip(state["w"], state["b"]))
    return {"neuron_specific_gate_split": len(set(gate_patterns)) > 1,
            "functionally_specialized": not g.functionally_collapsed(state, data)}
