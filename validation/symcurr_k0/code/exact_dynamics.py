from fractions import Fraction as F
from itertools import permutations


def _dot(left, right):
    return sum((a * b for a, b in zip(left, right)), F(0))


def make_state(a, w, b):
    return {"a": tuple(a), "w": tuple(tuple(row) for row in w), "b": tuple(b)}


def symmetric_state(a, w, b, width):
    return make_state([a] * width, [tuple(w)] * width, [b] * width)


def is_symmetric(state):
    return all(state["a"][j] == state["a"][0]
               and state["w"][j] == state["w"][0]
               and state["b"][j] == state["b"][0]
               for j in range(1, len(state["a"])))


def flatten(state):
    values = list(state["a"])
    for row in state["w"]:
        values.extend(row)
    values.extend(state["b"])
    return tuple(values)


def preactivation(state, neuron, x):
    return _dot(state["w"][neuron], x) + state["b"][neuron]


def predict(state, x):
    return sum((state["a"][j] * max(F(0), preactivation(state, j, x))
                for j in range(len(state["a"]))), F(0))


def empirical_risk(state, data):
    return sum(((predict(state, x) - y) ** 2 / 2 for x, y in data), F(0)) / len(data)


def sample_step(state, sample, eta, forced_gates=None):
    x, y = sample
    zs = tuple(preactivation(state, j, x) for j in range(len(state["a"])))
    gates = tuple(1 if z > 0 else 0 for z in zs) if forced_gates is None else tuple(forced_gates)
    prediction = sum((state["a"][j] * gates[j] * zs[j]
                      for j in range(len(state["a"]))), F(0))
    residual = prediction - y
    next_a, next_w, next_b = [], [], []
    for j, gate in enumerate(gates):
        next_a.append(state["a"][j] - eta * residual * gate * zs[j])
        next_w.append(tuple(state["w"][j][k]
                            - eta * residual * state["a"][j] * gate * x[k]
                            for k in range(len(x))))
        next_b.append(state["b"][j] - eta * residual * state["a"][j] * gate)
    output = make_state(next_a, next_w, next_b)
    return output, {"preactivations": zs, "gates": gates,
                    "prediction": prediction, "residual": residual}


def epoch(state, data, word, eta, epochs=1, forced_itinerary=None):
    current = state
    history = [state]
    audits = []
    visit = 0
    for _ in range(epochs):
        for index in word:
            forced = None if forced_itinerary is None else forced_itinerary[visit]
            current, audit = sample_step(current, data[index], eta, forced)
            history.append(current)
            audits.append(audit)
            visit += 1
    return current, history, audits


def rotate(word, places=1):
    places %= len(word)
    return tuple(word[places:]) + tuple(word[:places])


def cyclic_class(word):
    return min(rotate(tuple(word), shift) for shift in range(len(word)))


def all_permutations(size):
    return tuple(permutations(range(size)))


def permute_neurons(state, order):
    return make_state([state["a"][j] for j in order],
                      [state["w"][j] for j in order],
                      [state["b"][j] for j in order])


def neuron_prediction_vectors(state, data):
    return tuple(tuple(state["a"][j] * max(F(0), preactivation(state, j, x))
                       for x, _ in data) for j in range(len(state["a"])))


def _nonzero(vector):
    return any(value != 0 for value in vector)


def _proportional(left, right):
    return all(left[i] * right[j] == left[j] * right[i]
               for i in range(len(left)) for j in range(i + 1, len(left)))


def functionally_specialized(state, data):
    vectors = [vector for vector in neuron_prediction_vectors(state, data) if _nonzero(vector)]
    return any(not _proportional(vectors[i], vectors[j])
               for i in range(len(vectors)) for j in range(i + 1, len(vectors)))


def identity(size):
    return tuple(tuple(F(1) if row == col else F(0) for col in range(size))
                 for row in range(size))


def matmul(left, right):
    return tuple(tuple(sum((left[i][k] * right[k][j] for k in range(len(right))), F(0))
                       for j in range(len(right[0]))) for i in range(len(left)))


def matvec(matrix, vector):
    return tuple(sum((matrix[i][j] * vector[j] for j in range(len(vector))), F(0))
                 for i in range(len(matrix)))


def sample_blocks(a, w, b, sample, eta, width):
    x, y = sample
    u = tuple(x) + (F(1),)
    z = _dot(w, x) + b
    size = len(u) + 1
    if z <= 0:
        return identity(size), identity(size)
    residual = width * a * z - y
    coupling = width * a * z + residual
    tangent = ((F(1) - eta * width * z * z,)
               + tuple(-eta * coupling * value for value in u),)
    for row, value in enumerate(u):
        tangent += ((-eta * coupling * value,)
                    + tuple((F(1) if row == col else F(0))
                            - eta * width * a * a * value * u[col]
                            for col in range(len(u))),)
    transverse = ((F(1),) + tuple(-eta * residual * value for value in u),)
    for row, value in enumerate(u):
        transverse += ((-eta * residual * value,)
                       + tuple(F(1) if row == col else F(0)
                               for col in range(len(u))),)
    return tangent, transverse


def epoch_blocks(state, data, word, eta, epochs=1):
    if not is_symmetric(state):
        raise ValueError("epoch blocks require a symmetric base state")
    dimension = len(state["w"][0]) + 2
    tangent = identity(dimension)
    transverse = identity(dimension)
    current = state
    margins = []
    for _ in range(epochs):
        for index in word:
            sample = data[index]
            z = preactivation(current, 0, sample[0])
            margins.append(abs(z))
            t_block, m_block = sample_blocks(current["a"][0], current["w"][0],
                                               current["b"][0], sample, eta,
                                               len(current["a"]))
            tangent = matmul(t_block, tangent)
            transverse = matmul(m_block, transverse)
            current, _ = sample_step(current, sample, eta)
    return {"tangent": tangent, "transverse": transverse,
            "transverse_multiplicity": len(state["a"]) - 1,
            "minimum_gate_margin": min(margins), "terminal": current}


def cycle_certificate(state, data, word, eta, epochs=1):
    terminal, _, audits = epoch(state, data, word, eta, epochs)
    before, after = flatten(state), flatten(terminal)
    return {"cycle_residual": tuple(after[i] - before[i] for i in range(len(before))),
            "minimum_gate_margin": min(abs(z) for audit in audits
                                       for z in audit["preactivations"]),
            "strict_gates": all(z != 0 for audit in audits for z in audit["preactivations"]),
            "risk": empirical_risk(state, data)}

