from fractions import Fraction as F


def state(a, w, b):
    return {"a": tuple(a), "w": tuple(tuple(row) for row in w), "b": tuple(b)}


def _dot(u, v):
    return sum((x * y for x, y in zip(u, v)), F(0))


def preactivation(s, j, x):
    return _dot(s["w"][j], x) + s["b"][j]


def gates(s, x):
    return tuple(1 if preactivation(s, j, x) > 0 else 0 for j in range(len(s["a"])))


def predict(s, x):
    return sum((s["a"][j] * max(F(0), preactivation(s, j, x))
                for j in range(len(s["a"]))), F(0))


def predict_float(s, x):
    total = 0.0
    for j, a in enumerate(s["a"]):
        z = sum(float(v) * float(q) for v, q in zip(s["w"][j], x)) + float(s["b"][j])
        total += float(a) * max(0.0, z)
    return total


def step(s, x, y, eta, forced_gates=None):
    current_gates = gates(s, x) if forced_gates is None else tuple(forced_gates)
    zs = tuple(preactivation(s, j, x) for j in range(len(s["a"])))
    prediction = sum((s["a"][j] * current_gates[j] * zs[j]
                      for j in range(len(s["a"]))), F(0))
    residual = prediction - y
    next_a, next_w, next_b = [], [], []
    for j, gate in enumerate(current_gates):
        next_a.append(s["a"][j] - eta * residual * gate * zs[j])
        next_w.append(tuple(s["w"][j][k] - eta * residual * s["a"][j] * gate * x[k]
                            for k in range(len(x))))
        next_b.append(s["b"][j] - eta * residual * s["a"][j] * gate)
    out = state(next_a, next_w, next_b)
    audit = {"gates": current_gates, "preactivations": zs,
             "prediction": prediction, "residual": residual,
             "post_gates": gates(out, x)}
    return out, audit


def run(s, dataset, order, eta, epochs=1):
    history = [s]
    audits = []
    current = s
    for _ in range(epochs):
        for idx in order:
            x, y = dataset[idx]
            current, audit = step(current, x, y, eta)
            history.append(current)
            audits.append(audit)
    return current, history, audits


def activation_matrix(s, dataset):
    return tuple(tuple(1 if preactivation(s, j, x) > 0 else 0
                       for x, _ in dataset) for j in range(len(s["a"])))


def risk(s, dataset):
    return sum(((predict(s, x) - y) ** 2 / 2 for x, y in dataset), F(0)) / len(dataset)


def flatten(s):
    values = list(s["a"])
    for row in s["w"]:
        values.extend(row)
    values.extend(s["b"])
    return tuple(values)


def vector_sub(left, right):
    return tuple(x - y for x, y in zip(left, right))


def matmul(left, right):
    rows, inner, cols = len(left), len(right), len(right[0])
    return tuple(tuple(sum((left[i][k] * right[k][j] for k in range(inner)), F(0))
                       for j in range(cols)) for i in range(rows))


def identity(size):
    return tuple(tuple(F(1) if i == j else F(0) for j in range(size))
                 for i in range(size))


def coverage_matrix():
    return {
        "d": {1, 2}, "m": {1, 2, 3}, "n": {2, 3, 4},
        "one_pass": True, "two_epochs": True,
        "identical": True, "nonidentical": True,
        "zero_bias": True, "nonzero_bias": True,
        "exact_gate": True, "lr_boundary": True,
        "separable": True, "nonseparable": True,
        "permutations": True,
    }

