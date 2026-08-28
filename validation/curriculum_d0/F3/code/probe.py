from fractions import Fraction as F
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from exact_relu import (coverage_matrix, identity, matmul, preactivation,
                        predict, predict_float, state, step)


def _is_diagonal(s):
    return all(s["a"][j] == s["a"][0] and s["w"][j] == s["w"][0]
               and s["b"][j] == s["b"][0] for j in range(1, len(s["a"])))


def transverse_matrix(s, x, y, eta):
    if not _is_diagonal(s):
        raise ValueError("transverse matrix is defined on the identical-neuron diagonal")
    size = len(x) + 2
    z = preactivation(s, 0, x)
    if z <= 0:
        return identity(size)
    residual = predict(s, x) - y
    u = tuple(x) + (F(1),)
    scale = eta * residual
    first = (F(1),) + tuple(-scale * value for value in u)
    remaining = []
    for row, value in enumerate(u):
        remaining.append((-scale * value,) + tuple(
            F(1) if row == col else F(0) for col in range(len(u))))
    return (first,) + tuple(remaining)


def transverse_blocks(s, x, y, eta):
    block = transverse_matrix(s, x, y, eta)
    return tuple(block for _ in range(len(s["a"]) - 1))


def transverse_product(s, dataset, order, eta, epochs=1):
    size = len(dataset[0][0]) + 2
    product = identity(size)
    current = s
    for _ in range(epochs):
        for idx in order:
            x, y = dataset[idx]
            block = transverse_matrix(current, x, y, eta)
            product = matmul(block, product)
            current, _ = step(current, x, y, eta)
    return product, current


def characteristic_polynomial_3x3(matrix):
    """Return coefficients of det(lambda I - matrix) over exact rationals."""
    trace = sum((matrix[i][i] for i in range(3)), F(0))
    square = matmul(matrix, matrix)
    trace_square = sum((square[i][i] for i in range(3)), F(0))
    second = (trace * trace - trace_square) / 2
    determinant = (
        matrix[0][0] * (matrix[1][1] * matrix[2][2] - matrix[1][2] * matrix[2][1])
        - matrix[0][1] * (matrix[1][0] * matrix[2][2] - matrix[1][2] * matrix[2][0])
        + matrix[0][2] * (matrix[1][0] * matrix[2][1] - matrix[1][1] * matrix[2][0])
    )
    return (F(1), -trace, second, -determinant)


def _trim_polynomial(polynomial):
    polynomial = list(polynomial)
    while len(polynomial) > 1 and polynomial[0] == 0:
        polynomial.pop(0)
    return polynomial


def _polynomial_remainder(dividend, divisor):
    remainder = _trim_polynomial(dividend)
    divisor = _trim_polynomial(divisor)
    while len(remainder) >= len(divisor) and any(remainder):
        coefficient = remainder[0] / divisor[0]
        shift = len(remainder) - len(divisor)
        subtraction = [coefficient * value for value in divisor] + [F(0)] * shift
        remainder = _trim_polynomial([left - right for left, right in zip(remainder, subtraction)])
    return remainder


def _polynomial_value(polynomial, point):
    value = F(0)
    for coefficient in polynomial:
        value = value * point + coefficient
    return value


def sturm_root_count(polynomial, left, right):
    """Count distinct real roots in (left, right) when endpoints are not roots."""
    degree = len(polynomial) - 1
    derivative = [polynomial[i] * (degree - i) for i in range(degree)]
    sequence = [_trim_polynomial(polynomial), _trim_polynomial(derivative)]
    while len(sequence[-1]) > 1:
        remainder = _polynomial_remainder(sequence[-2], sequence[-1])
        sequence.append([-value for value in remainder])

    def variations(point):
        signs = []
        for member in sequence:
            value = _polynomial_value(member, point)
            if value:
                signs.append(1 if value > 0 else -1)
        return sum(signs[index] != signs[index - 1]
                   for index in range(1, len(signs)))

    if _polynomial_value(polynomial, left) == 0 or _polynomial_value(polynomial, right) == 0:
        raise ValueError("Sturm interval endpoints must not be roots")
    return variations(left) - variations(right)


def permute(s, order):
    return state([s["a"][j] for j in order], [s["w"][j] for j in order],
                 [s["b"][j] for j in order])


def audit_case():
    s = state([F(1), F(1)], [(F(1),), (F(1),)], [F(0), F(0)])
    out, _ = step(s, (F(1),), F(0), F(1, 2))
    diagonal_residual = (out["a"][0] - out["a"][1]
                         + out["w"][0][0] - out["w"][1][0]
                         + out["b"][0] - out["b"][1])
    exact = predict(s, (F(2, 3),))
    return {"diagonal_residual": diagonal_residual,
            "rational_float_gap": abs(float(exact) - predict_float(s, (2 / 3,)))}


if __name__ == "__main__":
    s = state([F(1), F(1)], [(F(1),), (F(1),)], [F(0), F(0)])
    data = [((F(1),), F(0)), ((F(-1),), F(1))]
    print(transverse_product(s, data, [0, 1], F(1, 4), 2)[0])
