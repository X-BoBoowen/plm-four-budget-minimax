from fractions import Fraction as F
import importlib.util
from pathlib import Path


def _load(name):
    path = Path(__file__).with_name(f"{name}.py")
    spec = importlib.util.spec_from_file_location(f"symcurr_k1_{name}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def frozen_grammar():
    values = tuple(F(value) for value in (-2, -1, 0, 1, 2))
    labels = tuple((a, b, c) for a in values for b in values for c in values
                   if not a == b == c)
    return {"inputs": (F(-1), F(0), F(1)), "labels": labels,
            "etas": (F(1, 8), F(1, 4), F(1, 2), F(1)),
            "orders": ((0, 1, 2), (0, 2, 1)), "epochs": (1, 2)}


def _quadratic_characteristic(matrix):
    return (F(1), -(matrix[0][0] + matrix[1][1]),
            matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0])


def exact_rescore_record(matrix, unit_vector, cycle_residual, gate_margin, risk,
                         curriculum, epochs):
    geometry, certificates = _load("geometry"), _load("certificates")
    quotient_data = geometry.induced_quotient(matrix, unit_vector)
    quotient_polynomial = _quadratic_characteristic(quotient_data["quotient"])
    stability = certificates.quadratic_schur_certificate(quotient_polynomial)
    jordan = geometry.unit_jordan_audit(matrix, unit_vector)
    exact_cycle = all(value == 0 for value in cycle_residual)
    return {"evidence": "EXACT PROOF", "cycle_residual": tuple(cycle_residual),
            "gate_margin": gate_margin, "strict_gates": gate_margin > 0,
            "risk": risk, "strict_positive_risk": exact_cycle and gate_margin > 0 and risk > 0,
            "curriculum": tuple(curriculum), "epochs": epochs,
            "unit_residual": quotient_data["unit_residual"],
            "quotient": quotient_data["quotient"],
            "quotient_polynomial": quotient_polynomial,
            "quotient_stable": stability["stable"],
            "jury_margins": stability["jury_margins"],
            "normal_to_tangent_coupling": quotient_data["normal_to_tangent_coupling"],
            "jordan": jordan}


def search_evidence(candidates):
    return "HEURISTIC" if candidates else "SEARCH NON-HIT — ZERO EVIDENCE"


def k0_executed_central_seeds():
    values = (-1.0, 0.0, 1.0)
    return tuple((a, w, b) for a in values for w in values for b in values)


def heuristic_quotient_metrics(matrix, unit_vector, tolerance=1e-9):
    import numpy as np
    matrix = np.asarray(matrix, dtype=float)
    unit_vector = np.asarray(unit_vector, dtype=float)
    residual = matrix @ unit_vector - unit_vector
    pivot = int(np.argmax(np.abs(unit_vector)))
    if abs(unit_vector[pivot]) <= tolerance:
        raise ValueError("zero vector cannot define a quotient")
    complement = [np.eye(len(unit_vector))[:, index]
                  for index in range(len(unit_vector)) if index != pivot]
    basis = np.column_stack([unit_vector] + complement)
    transformed = np.linalg.solve(basis, matrix @ basis)
    quotient = transformed[1:, 1:]
    eigenvalues = np.linalg.eigvals(quotient)
    radius = float(max(abs(value) for value in eigenvalues))
    shifted = matrix - np.eye(len(unit_vector))
    geometric = len(unit_vector) - int(np.linalg.matrix_rank(shifted, tol=tolerance))
    return {"evidence": "HEURISTIC",
            "unit_residual": float(np.max(np.abs(residual))),
            "quotient": quotient,
            "quotient_eigenvalues": tuple(complex(value) for value in eigenvalues),
            "quotient_radius": radius,
            "quotient_stable": radius < 1.0 - tolerance,
            "normal_to_tangent_coupling": tuple(float(value)
                                                for value in transformed[0, 1:]),
            "unit_geometric_multiplicity": geometric}
