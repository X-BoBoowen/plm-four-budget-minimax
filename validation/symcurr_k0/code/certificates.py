from fractions import Fraction as F


def matmul(left, right):
    return tuple(tuple(sum((left[i][k] * right[k][j] for k in range(len(right))), F(0))
                       for j in range(len(right[0]))) for i in range(len(left)))


def characteristic_polynomial_3x3(matrix):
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


def schur_stable_polynomial(polynomial):
    coefficients = tuple(polynomial)
    while len(coefficients) > 1:
        leading, constant = coefficients[0], coefficients[-1]
        if leading <= 0:
            coefficients = tuple(-value for value in coefficients)
            leading, constant = coefficients[0], coefficients[-1]
        if abs(constant) >= leading:
            return False
        coefficients = tuple(leading * coefficients[index]
                             - constant * coefficients[-index - 1]
                             for index in range(len(coefficients) - 1))
    return True


def schur_stable_matrix(matrix):
    if len(matrix) != 3:
        raise ValueError("the frozen primary certificate supports 3x3 d=1 blocks")
    return schur_stable_polynomial(characteristic_polynomial_3x3(matrix))


def full_stability(tangent, transverse):
    tangent_stable = schur_stable_matrix(tangent)
    transverse_stable = schur_stable_matrix(transverse)
    return {"tangent": tangent_stable, "transverse": transverse_stable,
            "full": tangent_stable and transverse_stable}

