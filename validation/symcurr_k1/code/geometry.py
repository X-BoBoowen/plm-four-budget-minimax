from fractions import Fraction as F
from math import isqrt


def _dot(left, right):
    return sum((a * b for a, b in zip(left, right)), F(0))


def _columns(state):
    return tuple((state["a"][j],) + tuple(state["w"][j]) + (state["b"][j],)
                 for j in range(len(state["a"])))


def proportional_state(c, q):
    if not c or any(value <= 0 for value in c):
        raise ValueError("all proportional coefficients must be positive")
    if len(q) < 3:
        raise ValueError("q must contain output weight, hidden weight, and bias")
    return {"a": tuple(value * q[0] for value in c),
            "w": tuple(tuple(value * coordinate for coordinate in q[1:-1])
                       for value in c),
            "b": tuple(value * q[-1] for value in c)}


def _fraction_sqrt(value):
    if value < 0:
        raise ValueError("negative rational has no real square root")
    numerator, denominator = isqrt(value.numerator), isqrt(value.denominator)
    if numerator * numerator != value.numerator or denominator * denominator != value.denominator:
        raise ValueError("normalization is not rational for this state")
    return F(numerator, denominator)


def proportional_coordinates(state):
    columns = _columns(state)
    pivot = next((index for index, value in enumerate(columns[0]) if value != 0), None)
    if pivot is None:
        raise ValueError("zero base vector has no positive-ratio coordinates")
    ratios = tuple(column[pivot] / columns[0][pivot] for column in columns)
    if any(value <= 0 for value in ratios):
        raise ValueError("state is not in the positive proportional manifold")
    for column, ratio in zip(columns, ratios):
        if column != tuple(ratio * value for value in columns[0]):
            raise ValueError("state is not proportional")
    width = len(columns)
    c0 = _fraction_sqrt(F(width) / sum((value * value for value in ratios), F(0)))
    c = tuple(c0 * value for value in ratios)
    q = tuple(value / c0 for value in columns[0])
    return c, q


def gauge_rescale(c, q, scale):
    if scale <= 0:
        raise ValueError("positive scale required")
    return (tuple(value / scale for value in c),
            tuple(scale * value for value in q))


def sample_step(state, sample, eta, forced_gates=None):
    x, y = sample
    preactivations = tuple(_dot(weight, x) + bias
                           for weight, bias in zip(state["w"], state["b"]))
    gates = (tuple(1 if value > 0 else 0 for value in preactivations)
             if forced_gates is None else tuple(forced_gates))
    prediction = sum((a * gate * z for a, gate, z
                      in zip(state["a"], gates, preactivations)), F(0))
    residual = prediction - y
    next_a, next_w, next_b = [], [], []
    for a, weight, bias, z, gate in zip(state["a"], state["w"], state["b"],
                                        preactivations, gates):
        next_a.append(a - eta * residual * gate * z)
        next_w.append(tuple(weight[k] - eta * residual * a * gate * x[k]
                            for k in range(len(x))))
        next_b.append(bias - eta * residual * a * gate)
    return {"a": tuple(next_a), "w": tuple(next_w), "b": tuple(next_b)}, {
        "preactivations": preactivations, "gates": gates,
        "prediction": prediction, "residual": residual}


def contribution_vectors(state, data):
    return tuple(tuple(a * max(F(0), _dot(weight, x) + bias) for x, _ in data)
                 for a, weight, bias in zip(state["a"], state["w"], state["b"]))


def _nonzero(vector):
    return any(value != 0 for value in vector)


def _proportional(left, right):
    return all(left[i] * right[j] == left[j] * right[i]
               for i in range(len(left)) for j in range(i + 1, len(left)))


def functionally_collapsed(state, data):
    vectors = contribution_vectors(state, data)
    nonzero = [vector for vector in vectors if _nonzero(vector)]
    return all(_proportional(nonzero[i], nonzero[j])
               for i in range(len(nonzero)) for j in range(i + 1, len(nonzero)))


def collapse_dimensions(input_dimension, width):
    per_neuron = input_dimension + 2
    ambient = width * per_neuron
    dimension = per_neuron + width - 1
    return {"ambient": ambient, "dimension": dimension,
            "codimension": ambient - dimension}


def ratio_tangent(q, coefficient_velocity):
    return tuple(tuple(coefficient * value for value in q)
                 for coefficient in coefficient_velocity)


def is_normalized_ratio_tangent(c, coefficient_velocity):
    return sum((left * right for left, right in zip(c, coefficient_velocity)), F(0)) == 0


def matmul(left, right):
    return tuple(tuple(sum((left[i][k] * right[k][j]
                            for k in range(len(right))), F(0))
                       for j in range(len(right[0]))) for i in range(len(left)))


def matvec(matrix, vector):
    return tuple(sum((matrix[i][j] * vector[j] for j in range(len(vector))), F(0))
                 for i in range(len(matrix)))


def _identity(size):
    return tuple(tuple(F(1) if i == j else F(0) for j in range(size))
                 for i in range(size))


def _inverse(matrix):
    size = len(matrix)
    augmented = [list(row) + list(identity_row)
                 for row, identity_row in zip(matrix, _identity(size))]
    for column in range(size):
        pivot = next((row for row in range(column, size)
                      if augmented[row][column] != 0), None)
        if pivot is None:
            raise ValueError("singular quotient basis")
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        divisor = augmented[column][column]
        augmented[column] = [value / divisor for value in augmented[column]]
        for row in range(size):
            if row == column:
                continue
            factor = augmented[row][column]
            if factor:
                augmented[row] = [left - factor * right
                                  for left, right in zip(augmented[row], augmented[column])]
    return tuple(tuple(row[size:]) for row in augmented)


def induced_quotient(matrix, unit_vector):
    size = len(unit_vector)
    if len(matrix) != size or any(len(row) != size for row in matrix):
        raise ValueError("dimension mismatch")
    residual = tuple(left - right for left, right in zip(matvec(matrix, unit_vector),
                                                          unit_vector))
    if any(residual):
        raise ValueError("the proposed unit line is not invariant")
    pivot = next((index for index, value in enumerate(unit_vector) if value != 0), None)
    if pivot is None:
        raise ValueError("zero vector cannot define a quotient")
    complement = [tuple(F(1) if row == column else F(0) for row in range(size))
                  for column in range(size) if column != pivot]
    columns = [tuple(unit_vector)] + complement
    basis = tuple(tuple(columns[column][row] for column in range(size))
                  for row in range(size))
    transformed = matmul(_inverse(basis), matmul(matrix, basis))
    if transformed[0][0] != 1 or any(transformed[row][0] != 0 for row in range(1, size)):
        raise ValueError("invariant-line coordinate construction failed")
    return {"unit_residual": residual,
            "quotient": tuple(tuple(transformed[i][j] for j in range(1, size))
                              for i in range(1, size)),
            "normal_to_tangent_coupling": tuple(transformed[0][j]
                                                for j in range(1, size)),
            "transformed": transformed, "basis": basis}


def _rank(matrix):
    rows = [list(row) for row in matrix]
    if not rows:
        return 0
    row_index = 0
    for column in range(len(rows[0])):
        pivot = next((row for row in range(row_index, len(rows))
                      if rows[row][column] != 0), None)
        if pivot is None:
            continue
        rows[row_index], rows[pivot] = rows[pivot], rows[row_index]
        divisor = rows[row_index][column]
        rows[row_index] = [value / divisor for value in rows[row_index]]
        for row in range(len(rows)):
            if row != row_index and rows[row][column] != 0:
                factor = rows[row][column]
                rows[row] = [left - factor * right
                             for left, right in zip(rows[row], rows[row_index])]
        row_index += 1
        if row_index == len(rows):
            break
    return row_index


def _determinant(matrix):
    if len(matrix) == 0:
        return F(1)
    if len(matrix) == 1:
        return matrix[0][0]
    if len(matrix) == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    total = F(0)
    for column, value in enumerate(matrix[0]):
        minor = tuple(tuple(row[j] for j in range(len(matrix)) if j != column)
                      for row in matrix[1:])
        total += (F(1) if column % 2 == 0 else F(-1)) * value * _determinant(minor)
    return total


def _characteristic_3x3(matrix):
    trace = sum((matrix[i][i] for i in range(3)), F(0))
    square = matmul(matrix, matrix)
    trace_square = sum((square[i][i] for i in range(3)), F(0))
    second = (trace * trace - trace_square) / 2
    return (F(1), -trace, second, -_determinant(matrix))


def _synthetic_at_one(polynomial):
    quotient = [polynomial[0]]
    for coefficient in polynomial[1:-1]:
        quotient.append(coefficient + quotient[-1])
    remainder = polynomial[-1] + quotient[-1]
    return tuple(quotient), remainder


def unit_jordan_audit(matrix, unit_vector):
    size = len(matrix)
    quotient = induced_quotient(matrix, unit_vector)["quotient"]
    if size != 3:
        raise ValueError("the frozen primary audit is three-dimensional")
    polynomial = _characteristic_3x3(matrix)
    multiplicity = 0
    working = polynomial
    while len(working) > 1:
        divided, remainder = _synthetic_at_one(working)
        if remainder != 0:
            break
        multiplicity += 1
        working = divided
    shifted = tuple(tuple(matrix[i][j] - (F(1) if i == j else F(0))
                          for j in range(size)) for i in range(size))
    geometric = size - _rank(shifted)
    quotient_shifted = tuple(tuple(quotient[i][j] - (F(1) if i == j else F(0))
                                    for j in range(size - 1)) for i in range(size - 1))
    return {"algebraic_multiplicity": multiplicity,
            "geometric_multiplicity": geometric,
            "semisimple": multiplicity == geometric,
            "quotient_retains_unit": _determinant(quotient_shifted) == 0}
