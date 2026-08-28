def legal_search_stage(sample_count, algebraic_n3_obstruction):
    if sample_count == 2:
        return "obstruction_only"
    if sample_count == 3:
        return "primary"
    if sample_count == 4:
        return "escalation" if algebraic_n3_obstruction else "forbidden"
    return "outside_frozen_envelope"


def classify_search_result(candidates):
    return "HEURISTIC" if candidates else "SEARCH NON-HIT — ZERO EVIDENCE"


def frozen_label_triples():
    values = (-2, -1, 0, 1, 2)
    return tuple((left, middle, right) for left in values for middle in values
                 for right in values if not left == middle == right)


def frozen_symmetric_seeds():
    values = (-2.0, -1.0, -0.5, 0.0, 0.5, 1.0, 2.0)
    return tuple((a, w, b) for a in values for w in values for b in values)


def _matmul(left, right):
    import numpy as np
    return np.asarray(left, dtype=float) @ np.asarray(right, dtype=float)


def _symmetric_step_and_blocks(point, sample, eta, width=2):
    import numpy as np
    a, w, b = map(float, point)
    x, y = float(sample[0][0]), float(sample[1])
    z = w * x + b
    if z <= 0.0:
        return np.asarray((a, w, b)), np.eye(3), np.eye(3), z
    residual = width * a * z - y
    u = np.asarray((x, 1.0))
    coupling = width * a * z + residual
    tangent = np.empty((3, 3))
    tangent[0, 0] = 1.0 - eta * width * z * z
    tangent[0, 1:] = -eta * coupling * u
    tangent[1:, 0] = -eta * coupling * u
    tangent[1:, 1:] = np.eye(2) - eta * width * a * a * np.outer(u, u)
    transverse = np.eye(3)
    transverse[0, 1:] = -eta * residual * u
    transverse[1:, 0] = -eta * residual * u
    next_point = np.asarray((a - eta * residual * z,
                             w - eta * residual * a * x,
                             b - eta * residual * a))
    return next_point, tangent, transverse, z


def _cycle_data(point, data, word, eta, epochs, width=2):
    import numpy as np
    current = np.asarray(point, dtype=float)
    tangent = np.eye(3)
    transverse = np.eye(3)
    margins = []
    itinerary = []
    for _ in range(epochs):
        for index in word:
            current, t_block, m_block, z = _symmetric_step_and_blocks(
                current, data[index], eta, width)
            tangent = _matmul(t_block, tangent)
            transverse = _matmul(m_block, transverse)
            margins.append(abs(z))
            itinerary.append(1 if z > 0.0 else 0)
    return current, tangent, transverse, min(margins), tuple(itinerary)


def newton_symmetric_cycle(data, word, eta, seed, epochs=1, width=2,
                           tolerance=1e-11, max_iterations=40):
    import numpy as np
    point = np.asarray(seed, dtype=float)
    converged = False
    for _ in range(max_iterations):
        terminal, tangent, transverse, margin, itinerary = _cycle_data(
            point, data, word, eta, epochs, width)
        residual = terminal - point
        residual_norm = float(np.max(np.abs(residual)))
        if residual_norm <= tolerance:
            converged = True
            break
        try:
            delta = np.linalg.solve(tangent - np.eye(3), -residual)
        except np.linalg.LinAlgError:
            break
        if not np.all(np.isfinite(delta)) or np.max(np.abs(delta)) > 16.0:
            break
        point = point + delta
        if np.max(np.abs(point)) > 8.0:
            break

    terminal, tangent, transverse, margin, itinerary = _cycle_data(
        point, data, word, eta, epochs, width)
    residual_norm = float(np.max(np.abs(terminal - point)))
    tangent_radius = float(max(abs(np.linalg.eigvals(tangent))))
    transverse_radius = float(max(abs(np.linalg.eigvals(transverse))))
    risk = sum((width * point[0] * max(0.0, point[1] * sample[0][0] + point[2])
                - sample[1]) ** 2 / 2 for sample in data) / len(data)
    return {"converged": converged and residual_norm <= tolerance,
            "point": tuple(float(value) for value in point),
            "cycle_residual": residual_norm, "gate_margin": float(margin),
            "itinerary": itinerary, "risk": float(risk),
            "tangent_radius": tangent_radius,
            "transverse_radius": transverse_radius,
            "tangent_stable": tangent_radius < 1.0 - 1e-9,
            "transverse_stable": transverse_radius < 1.0 - 1e-9,
            "full_stable": max(tangent_radius, transverse_radius) < 1.0 - 1e-9}
