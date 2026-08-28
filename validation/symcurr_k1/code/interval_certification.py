from dataclasses import dataclass
from fractions import Fraction as F


@dataclass(frozen=True)
class Interval:
    lower: F
    upper: F

    def __post_init__(self):
        object.__setattr__(self, "lower", F(self.lower))
        object.__setattr__(self, "upper", F(self.upper))
        if self.lower > self.upper:
            raise ValueError("interval lower endpoint exceeds upper endpoint")

    @classmethod
    def point(cls, value):
        return cls(F(value), F(value))

    def contains(self, value):
        return self.lower <= value <= self.upper

    def interior_contains(self, other):
        return self.lower < other.lower and other.upper < self.upper

    def __add__(self, other):
        other = as_interval(other)
        return Interval(self.lower + other.lower, self.upper + other.upper)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.upper, -self.lower)

    def __sub__(self, other):
        return self + (-as_interval(other))

    def __rsub__(self, other):
        return as_interval(other) - self

    def __mul__(self, other):
        other = as_interval(other)
        products = (self.lower * other.lower, self.lower * other.upper,
                    self.upper * other.lower, self.upper * other.upper)
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = as_interval(other)
        if other.lower <= 0 <= other.upper:
            raise ZeroDivisionError("interval denominator contains zero")
        reciprocal = Interval(min(F(1) / other.lower, F(1) / other.upper),
                              max(F(1) / other.lower, F(1) / other.upper))
        return self * reciprocal


def as_interval(value):
    return value if isinstance(value, Interval) else Interval.point(value)


def _identity(size):
    return tuple(tuple(Interval.point(F(1) if i == j else F(0))
                       for j in range(size)) for i in range(size))


def _matmul(left, right):
    return tuple(tuple(sum((left[i][k] * right[k][j] for k in range(len(right))),
                           Interval.point(F(0)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def _rational_matvec(matrix, vector):
    return tuple(sum((matrix[i][j] * vector[j] for j in range(len(vector))), F(0))
                 for i in range(len(matrix)))


def _rational_interval_matmul(left, right):
    return tuple(tuple(sum((Interval.point(left[i][k]) * right[k][j]
                            for k in range(len(right))), Interval.point(F(0)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def rational_inverse(matrix):
    size = len(matrix)
    identity = [[F(1) if i == j else F(0) for j in range(size)] for i in range(size)]
    rows = [list(row) + identity_row for row, identity_row in zip(matrix, identity)]
    for column in range(size):
        pivot = next((row for row in range(column, size) if rows[row][column]), None)
        if pivot is None:
            raise ValueError("singular rational matrix")
        rows[column], rows[pivot] = rows[pivot], rows[column]
        divisor = rows[column][column]
        rows[column] = [value / divisor for value in rows[column]]
        for row in range(size):
            if row == column:
                continue
            factor = rows[row][column]
            if factor:
                rows[row] = [left - factor * right
                             for left, right in zip(rows[row], rows[column])]
    return tuple(tuple(row[size:]) for row in rows)


def krawczyk_box(center, residual, jacobian_box, inverse_center_jacobian, radii):
    size = len(center)
    correction = _rational_matvec(inverse_center_jacobian, residual)
    new_center = tuple(center[i] - correction[i] for i in range(size))
    product = _rational_interval_matmul(inverse_center_jacobian, jacobian_box)
    defect = tuple(tuple(Interval.point(F(1) if i == j else F(0)) - product[i][j]
                         for j in range(size)) for i in range(size))
    deltas = tuple(Interval(-radius, radius) for radius in radii)
    image = []
    for i in range(size):
        remainder = sum((defect[i][j] * deltas[j] for j in range(size)),
                        Interval.point(F(0)))
        image.append(Interval.point(new_center[i]) + remainder)
    box = tuple(Interval(center[i] - radii[i], center[i] + radii[i])
                for i in range(size))
    strict = all(box[i].interior_contains(image[i]) for i in range(size))
    return {"image": tuple(image), "box": box, "strict_inclusion": strict,
            "unique_root": strict, "newton_center": new_center}


def symmetric_interval_step(box, sample, eta, width=2, forced_gate=None):
    x, y = sample
    a, hidden, bias = box[0], box[1:-1], box[-1]
    z = sum((hidden[k] * x[k] for k in range(len(x))), Interval.point(F(0))) + bias
    if forced_gate is None:
        if z.lower > 0:
            gate = 1
        elif z.upper <= 0:
            gate = 0
        else:
            raise ValueError("interval crosses a ReLU gate")
    else:
        gate = forced_gate
    if gate == 0:
        return tuple(box), z
    residual = width * a * z - y
    next_a = a - eta * residual * z
    next_hidden = tuple(hidden[k] - eta * residual * a * x[k]
                        for k in range(len(x)))
    next_bias = bias - eta * residual * a
    return (next_a,) + next_hidden + (next_bias,), z


def symmetric_interval_tangent(box, sample, eta, width=2, forced_gate=None):
    x, y = sample
    u = tuple(x) + (F(1),)
    a, hidden, bias = box[0], box[1:-1], box[-1]
    z = sum((hidden[k] * x[k] for k in range(len(x))), Interval.point(F(0))) + bias
    if forced_gate is None:
        if z.lower > 0:
            gate = 1
        elif z.upper <= 0:
            gate = 0
        else:
            raise ValueError("interval crosses a ReLU gate")
    else:
        gate = forced_gate
    size = len(box)
    if gate == 0:
        return _identity(size), z
    residual = width * a * z - y
    coupling = width * a * z + residual
    rows = [(Interval.point(F(1)) - eta * width * z * z,) +
            tuple(-eta * coupling * value for value in u)]
    for row, value in enumerate(u):
        rows.append((-eta * coupling * value,) + tuple(
            Interval.point(F(1) if row == column else F(0))
            - eta * width * a * a * value * u[column]
            for column in range(len(u))))
    return tuple(rows), z


def symmetric_interval_transverse(box, sample, eta, width=2, forced_gate=None):
    x, y = sample
    u = tuple(x) + (F(1),)
    a, hidden, bias = box[0], box[1:-1], box[-1]
    z = sum((hidden[k] * x[k] for k in range(len(x))), Interval.point(F(0))) + bias
    if forced_gate is None:
        if z.lower > 0:
            gate = 1
        elif z.upper <= 0:
            gate = 0
        else:
            raise ValueError("interval crosses a ReLU gate")
    else:
        gate = forced_gate
    size = len(box)
    if gate == 0:
        return _identity(size), z
    residual = width * a * z - y
    rows = [(Interval.point(F(1)),) +
            tuple(-eta * residual * value for value in u)]
    for row, value in enumerate(u):
        rows.append((-eta * residual * value,) + tuple(
            Interval.point(F(1) if row == column else F(0))
            for column in range(len(u))))
    return tuple(rows), z


def interval_cycle_map_and_tangent(box, data, word, eta, epochs, itinerary):
    current = tuple(box)
    product = _identity(len(box))
    gate_intervals = []
    visit = 0
    for _ in range(epochs):
        for index in word:
            tangent, gate_interval = symmetric_interval_tangent(
                current, data[index], eta, forced_gate=itinerary[visit])
            product = _matmul(tangent, product)
            current, _ = symmetric_interval_step(
                current, data[index], eta, forced_gate=itinerary[visit])
            gate_intervals.append(gate_interval)
            visit += 1
    return current, product, tuple(gate_intervals)


def interval_cycle_transverse(box, data, word, eta, epochs, itinerary, width=2):
    current = tuple(box)
    product = _identity(len(box))
    gate_intervals = []
    visit = 0
    for _ in range(epochs):
        for index in word:
            transverse, gate_interval = symmetric_interval_transverse(
                current, data[index], eta, width=width,
                forced_gate=itinerary[visit])
            product = _matmul(transverse, product)
            current, _ = symmetric_interval_step(
                current, data[index], eta, width=width,
                forced_gate=itinerary[visit])
            gate_intervals.append(gate_interval)
            visit += 1
    return product, tuple(gate_intervals)


def _point_matrix(interval_matrix):
    result = []
    for row in interval_matrix:
        if any(value.lower != value.upper for value in row):
            raise ValueError("matrix is not point-valued")
        result.append(tuple(value.lower for value in row))
    return tuple(result)


def certify_cycle_krawczyk(center, radius, data, word, eta, epochs, itinerary):
    center = tuple(F(value) for value in center)
    radii = tuple(F(radius) for _ in center)
    point_box = tuple(Interval.point(value) for value in center)
    point_terminal, point_tangent, point_gates = interval_cycle_map_and_tangent(
        point_box, data, word, eta, epochs, itinerary)
    terminal_point = tuple(value.lower for value in point_terminal)
    residual = tuple(terminal_point[i] - center[i] for i in range(len(center)))
    tangent_point = _point_matrix(point_tangent)
    jacobian_point = tuple(tuple(tangent_point[i][j] - (F(1) if i == j else F(0))
                                 for j in range(len(center))) for i in range(len(center)))
    inverse = rational_inverse(jacobian_point)
    box = tuple(Interval(center[i] - radii[i], center[i] + radii[i])
                for i in range(len(center)))
    terminal_box, tangent_box, gate_boxes = interval_cycle_map_and_tangent(
        box, data, word, eta, epochs, itinerary)
    jacobian_box = tuple(tuple(tangent_box[i][j] - (F(1) if i == j else F(0))
                                   for j in range(len(center))) for i in range(len(center)))
    krawczyk = krawczyk_box(center, residual, jacobian_box, inverse, radii)
    strict_gates = all((gate == 1 and interval.lower > 0)
                       or (gate == 0 and interval.upper < 0)
                       for gate, interval in zip(itinerary, gate_boxes))
    krawczyk.update({"strict_gates": strict_gates,
                     "gate_intervals": gate_boxes,
                     "terminal_box": terminal_box,
                     "tangent_box": tangent_box,
                     "point_residual": residual})
    return krawczyk


def interval_schur_certificate(polynomial):
    coefficients = tuple(polynomial)
    margins = []
    while len(coefficients) > 1:
        leading, constant = coefficients[0], coefficients[-1]
        if leading.upper < 0:
            coefficients = tuple(-value for value in coefficients)
            leading, constant = coefficients[0], coefficients[-1]
        if leading.lower <= 0:
            return {"stable": False, "reason": "leading coefficient sign unresolved",
                    "margins": tuple(margins)}
        constant_abs_upper = max(abs(constant.lower), abs(constant.upper))
        margin = leading.lower - constant_abs_upper
        margins.append(margin)
        if margin <= 0:
            return {"stable": False, "reason": "Schur margin not certified",
                    "margins": tuple(margins)}
        coefficients = tuple(leading * coefficients[index]
                             - constant * coefficients[-index - 1]
                             for index in range(len(coefficients) - 1))
    return {"stable": True, "reason": "all recursive margins positive",
            "margins": tuple(margins)}


def _determinant_3x3(matrix):
    return (matrix[0][0] * (matrix[1][1] * matrix[2][2] - matrix[1][2] * matrix[2][1])
            - matrix[0][1] * (matrix[1][0] * matrix[2][2] - matrix[1][2] * matrix[2][0])
            + matrix[0][2] * (matrix[1][0] * matrix[2][1] - matrix[1][1] * matrix[2][0]))


def interval_characteristic_3x3(matrix):
    trace = sum((matrix[i][i] for i in range(3)), Interval.point(F(0)))
    square = _matmul(matrix, matrix)
    trace_square = sum((square[i][i] for i in range(3)), Interval.point(F(0)))
    second = (trace * trace - trace_square) / 2
    return (Interval.point(F(1)), -trace, second, -_determinant_3x3(matrix))


def quotient_polynomial_from_unit_cubic(cubic):
    one, c2, c1, c0 = cubic
    if one.lower != 1 or one.upper != 1:
        raise ValueError("monic cubic required")
    quotient = (Interval.point(F(1)), c2 + 1, c1 + c2 + 1)
    unit_remainder = c0 + c1 + c2 + 1
    return quotient, unit_remainder


def interval_risk(box, data, width=2):
    a, hidden, bias = box[0], box[1:-1], box[-1]
    total = Interval.point(F(0))
    for x, y in data:
        z = sum((hidden[k] * x[k] for k in range(len(x))), Interval.point(F(0))) + bias
        if z.lower > 0:
            prediction = width * a * z
        elif z.upper <= 0:
            prediction = Interval.point(F(0))
        else:
            raise ValueError("risk interval crosses a gate")
        residual = prediction - y
        total += residual * residual / 2
    return total / len(data)
