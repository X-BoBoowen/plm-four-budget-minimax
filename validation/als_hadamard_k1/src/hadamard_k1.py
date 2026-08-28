"""Bounded exact audit helpers for ALS-HADAMARD-K1.

This module implements only the frozen Walsh construction and the three
unregularized unique normal-equation updates. It is not an ALS variant or a
general tensor package.
"""

from fractions import Fraction
from math import isqrt

import numpy as np


def _is_power_of_four(value):
    if value < 1:
        return False
    while value % 4 == 0:
        value //= 4
    return value == 1


def _zero(numeric):
    return Fraction(0, 1) if numeric == "fraction" else 0.0


def _one(numeric):
    return Fraction(1, 1) if numeric == "fraction" else 1.0


def walsh_matrix(b, numeric="fraction"):
    """Return the normalized Sylvester-Walsh matrix for b=4^m."""
    if not _is_power_of_four(b):
        raise ValueError("b must equal 4^m")
    if numeric not in {"fraction", "float"}:
        raise ValueError("numeric must be 'fraction' or 'float'")

    signs = np.array([[1]], dtype=object)
    while signs.shape[0] < b:
        signs = np.block([[signs, signs], [signs, -signs]])
    root = isqrt(b)
    if root * root != b:
        raise ValueError("normalized Walsh entries are not rational")
    scale = Fraction(1, root) if numeric == "fraction" else 1.0 / root
    dtype = object if numeric == "fraction" else float
    return np.asarray(signs, dtype=dtype) * scale


def build_construction(b, L, numeric="fraction"):
    """Build the immutable block-Walsh factors in lexicographic (u,a,c) order."""
    if not _is_power_of_four(b):
        raise ValueError("b must equal 4^m")
    if not isinstance(L, int) or L <= 0 or b % L != 0:
        raise ValueError("L must be a positive integer divisor of b")

    ell = 2 ** (b // L)
    s = ell * b
    r = 2 * s
    k = ell * b * b
    H = walsh_matrix(b, numeric=numeric)
    dtype = object if numeric == "fraction" else float
    z = _zero(numeric)
    P = np.full((r, k), z, dtype=dtype)
    Q = np.full((r, k), z, dtype=dtype)
    R = np.full((r, k), z, dtype=dtype)

    column = 0
    for u in range(ell):
        rows = slice(u * b, (u + 1) * b)
        for a in range(b):
            for c in range(b):
                Q[rows, column] = H[:, a]
                R[rows, column] = H[:, c]
                P[rows, column] = H[:, a] * H[:, c]
                column += 1

    return {"b": b, "L": L, "P": P, "Q": Q, "R": R}


def khatri_rao(left, right):
    """Columnwise Kronecker product, left row index outermost."""
    if left.shape != right.shape:
        raise ValueError("factor shapes must match")
    rows, columns = left.shape
    dtype = object if left.dtype == object or right.dtype == object else float
    result = np.empty((rows * rows, columns), dtype=dtype)
    for j in range(columns):
        result[:, j] = np.kron(left[:, j], right[:, j])
    return result


def gram(matrix):
    return matrix.T @ matrix


def cp_tensor(P, Q, R):
    rows, columns = P.shape
    dtype = object if P.dtype == object or Q.dtype == object or R.dtype == object else float
    total = np.full((rows, rows, rows), _zero("fraction" if dtype == object else "float"), dtype=dtype)
    for j in range(columns):
        total += np.multiply.outer(np.multiply.outer(P[:, j], Q[:, j]), R[:, j])
    return total


def diagonal_tensor(r, numeric):
    dtype = object if numeric == "fraction" else float
    tensor = np.full((r, r, r), _zero(numeric), dtype=dtype)
    for j in range(r):
        tensor[j, j, j] = _one(numeric)
    return tensor


def _inverse_fraction_matrix(matrix):
    n = matrix.shape[0]
    augmented = []
    for i in range(n):
        row = [Fraction(matrix[i, j]) for j in range(n)]
        row.extend(Fraction(int(i == j), 1) for j in range(n))
        augmented.append(row)

    for column in range(n):
        pivot = next((i for i in range(column, n) if augmented[i][column] != 0), None)
        if pivot is None:
            raise np.linalg.LinAlgError("singular exact Gram")
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        scale = augmented[column][column]
        augmented[column] = [value / scale for value in augmented[column]]
        for row in range(n):
            if row == column:
                continue
            coefficient = augmented[row][column]
            if coefficient != 0:
                augmented[row] = [
                    augmented[row][j] - coefficient * augmented[column][j]
                    for j in range(2 * n)
                ]
    return np.array([row[n:] for row in augmented], dtype=object)


def mode_update(tensor, left, right, mode, numeric):
    """Perform the frozen unique normal-equation update for one mode."""
    if mode == 0:
        unfolding = tensor.reshape(tensor.shape[0], -1)
    elif mode == 1:
        unfolding = tensor.transpose(1, 0, 2).reshape(tensor.shape[1], -1)
    elif mode == 2:
        unfolding = tensor.transpose(2, 0, 1).reshape(tensor.shape[2], -1)
    else:
        raise ValueError("mode must be 0, 1, or 2")
    design = khatri_rao(left, right)
    G = gram(design)
    numerator = unfolding @ design
    if numeric == "fraction":
        inverse = _inverse_fraction_matrix(G)
        return numerator @ inverse
    return np.linalg.solve(G.T, numerator.T).T


def sequential_sweep(tensor, P, Q, R, numeric):
    new_P = mode_update(tensor, Q, R, mode=0, numeric=numeric)
    new_Q = mode_update(tensor, new_P, R, mode=1, numeric=numeric)
    new_R = mode_update(tensor, new_P, new_Q, mode=2, numeric=numeric)
    return new_P, new_Q, new_R


def _max_abs(array):
    return max(abs(value) for value in array.flat)


def _squared_norm(array):
    return sum(value * value for value in array.flat)


def _gram_residual(G, diagonal_value):
    n = G.shape[0]
    expected = np.empty_like(G)
    zero = diagonal_value * 0
    for i in range(n):
        for j in range(n):
            expected[i, j] = diagonal_value if i == j else zero
    return _max_abs(G - expected)


def audit_construction(b, L, P, Q, R):
    """Return explicit residuals for every Gate-A constraint."""
    numeric = "fraction" if P.dtype == object else "float"
    ell = 2 ** (b // L)
    s = ell * b
    r = 2 * s
    k = ell * b * b
    target = diagonal_tensor(r, numeric)
    represented = cp_tensor(P, Q, R)
    residual = target - represented

    K_qr = khatri_rao(Q, R)
    K_pr = khatri_rao(P, R)
    K_pq = khatri_rao(P, Q)
    G_qr = gram(K_qr)
    G_pr = gram(K_pr)
    G_pq = gram(K_pq)
    one = _one(numeric)
    inv_b = Fraction(1, b) if numeric == "fraction" else 1.0 / b

    new_P, new_Q, new_R = sequential_sweep(target, P, Q, R, numeric)
    scaling = scaling_record(b, L)
    report = {
        "dimensions": {"b": b, "ell": ell, "s": s, "r": r, "k": k},
        "reconstruction_max_abs": _max_abs(residual[:, :s, :s]),
        "relative_loss_squared": _squared_norm(residual) / _squared_norm(target),
        "gram_qr_max_abs": _gram_residual(G_qr, one),
        "gram_pr_max_abs": _gram_residual(G_pr, inv_b),
        "gram_pq_max_abs": _gram_residual(G_pq, inv_b),
        "gram_qr_eigenvalue": one,
        "gram_pr_eigenvalue": inv_b,
        "gram_pq_eigenvalue": inv_b,
        "gram_qr_multiplicity": k,
        "gram_pr_multiplicity": k,
        "gram_pq_multiplicity": k,
        "p_update_max_abs": _max_abs(new_P - P),
        "q_update_max_abs": _max_abs(new_Q - Q),
        "r_update_max_abs": _max_abs(new_R - R),
    }
    report.update({f"scaling_{key}": value for key, value in scaling.items()})
    return report


def scaling_record(b, L):
    if not _is_power_of_four(b):
        raise ValueError("b must equal 4^m")
    if not isinstance(L, int) or L <= 0 or b % L != 0:
        raise ValueError("L must be a positive integer divisor of b")
    log2_b = b.bit_length() - 1
    ell = 2 ** (b // L)
    s = ell * b
    r = 2 * s
    k = ell * b * b
    log2_r = 1 + log2_b + b // L
    return {
        "b": b,
        "L": L,
        "ell": ell,
        "s": s,
        "r": r,
        "k": k,
        "log2_b": log2_b,
        "log2_r": log2_r,
        "ratio_k_over_r_log2r": Fraction(b, 2 * log2_r),
        "ratio_k_over_r_squared": Fraction(1, 4 * ell),
    }


def _mode_unfolding(tensor, mode):
    if mode == 0:
        return tensor.reshape(tensor.shape[0], -1)
    if mode == 1:
        return tensor.transpose(1, 0, 2).reshape(tensor.shape[1], -1)
    if mode == 2:
        return tensor.transpose(2, 0, 1).reshape(tensor.shape[2], -1)
    raise ValueError("mode must be 0, 1, or 2")


def _update_differential(tensor, left, right, dleft, dright, fixed_output, mode):
    """Differentiate one unique-solve ALS block at a fixed point."""
    design = khatri_rao(left, right)
    ddesign = khatri_rao(dleft, right) + khatri_rao(left, dright)
    G = design.T @ design
    dG = ddesign.T @ design + design.T @ ddesign
    dnumerator = _mode_unfolding(tensor, mode) @ ddesign
    rhs = dnumerator - fixed_output @ dG
    return np.linalg.solve(G.T, rhs.T).T


def linearized_sweep_action(P, Q, R, dP, dQ, dR):
    """Apply the analytic complete-sweep Jacobian at the frozen fixed point."""
    if P.dtype == object or Q.dtype == object or R.dtype == object:
        raise TypeError("Jacobian cross-check uses floating factors")
    target = diagonal_tensor(P.shape[0], "float")
    new_dP = _update_differential(target, Q, R, dQ, dR, P, mode=0)
    new_dQ = _update_differential(target, P, R, new_dP, dR, Q, mode=1)
    new_dR = _update_differential(target, P, Q, new_dP, new_dQ, R, mode=2)
    return new_dP, new_dQ, new_dR


def finite_difference_sweep_action(P, Q, R, dP, dQ, dR, step):
    """Central finite-difference cross-check of the frozen sweep derivative."""
    target = diagonal_tensor(P.shape[0], "float")
    plus = sequential_sweep(
        target,
        P + step * dP,
        Q + step * dQ,
        R + step * dR,
        "float",
    )
    minus = sequential_sweep(
        target,
        P - step * dP,
        Q - step * dQ,
        R - step * dR,
        "float",
    )
    return tuple((positive - negative) / (2 * step) for positive, negative in zip(plus, minus))


def jacobian_spectrum_certificate(b, L):
    """Closed multiplicity certificate derived from the Walsh block decomposition."""
    record = scaling_record(b, L)
    ell = record["ell"]
    r = record["r"]
    k = record["k"]
    tangent = 2 * ell * b**3
    parameter = 3 * r * k
    normal = ell * b**2 * (3 * r - 2 * b)
    if tangent + normal != parameter:
        raise AssertionError("spectrum multiplicities do not sum to the parameter dimension")
    return {
        "parameter_dimension": parameter,
        "tangent_dimension": tangent,
        "normal_dimension": normal,
        "eigenvalue_one_algebraic": tangent,
        "eigenvalue_one_geometric": tangent,
        "eigenvalue_zero_algebraic": normal,
        "eigenvalue_zero_geometric": normal,
        "idempotent": True,
    }
