"""Independent exact K1-R1 Hessian/Gauss--Seidel certificate.

This module intentionally does not import the original K1 implementation.
It constructs the b=4 Walsh factors, CP differential, scaled Hessian blocks,
and ordered block-minimization linearization directly with exact arithmetic.
"""

from fractions import Fraction


B = 4
L = 4
ELL = 2
R_DIM = 16
K = 32
MODE_DIM = R_DIM * K
PARAMETER_DIM = 3 * MODE_DIM


def _sylvester_signs():
    signs = [[1]]
    while len(signs) < B:
        signs = [
            row + row for row in signs
        ] + [
            row + [-value for value in row] for row in signs
        ]
    return signs


def _build_factors():
    signs = _sylvester_signs()
    walsh = [[Fraction(signs[row][column], 2) for column in range(B)] for row in range(B)]
    factors = [[[Fraction(0) for _ in range(K)] for _ in range(R_DIM)] for _ in range(3)]
    P, Q, R = factors
    column = 0
    for block in range(ELL):
        start = block * B
        for a in range(B):
            for c in range(B):
                for local_row in range(B):
                    row = start + local_row
                    Q[row][column] = walsh[local_row][a]
                    R[row][column] = walsh[local_row][c]
                    P[row][column] = walsh[local_row][a] * walsh[local_row][c]
                column += 1
    return walsh, factors


def _tensor_index(i, j, h):
    return (i * R_DIM + j) * R_DIM + h


def _nonzero_rows(factor, column):
    return [(row, factor[row][column]) for row in range(R_DIM) if factor[row][column] != 0]


def _build_scaled_differential(factors):
    """Return B_mode=8*A_mode as exact integer sparse columns and rows."""
    P, Q, R = factors
    sparse_columns = [[None for _ in range(MODE_DIM)] for _ in range(3)]

    for column in range(K):
        p_rows = _nonzero_rows(P, column)
        q_rows = _nonzero_rows(Q, column)
        r_rows = _nonzero_rows(R, column)

        for varied_row in range(R_DIM):
            p_variable = varied_row * K + column
            p_entries = []
            for q_row, q_value in q_rows:
                for r_row, r_value in r_rows:
                    scaled = 8 * q_value * r_value
                    if scaled.denominator != 1:
                        raise AssertionError("P differential did not scale to integers")
                    p_entries.append((_tensor_index(varied_row, q_row, r_row), scaled.numerator))
            sparse_columns[0][p_variable] = tuple(p_entries)

            q_variable = varied_row * K + column
            q_entries = []
            for p_row, p_value in p_rows:
                for r_row, r_value in r_rows:
                    scaled = 8 * p_value * r_value
                    if scaled.denominator != 1:
                        raise AssertionError("Q differential did not scale to integers")
                    q_entries.append((_tensor_index(p_row, varied_row, r_row), scaled.numerator))
            sparse_columns[1][q_variable] = tuple(q_entries)

            r_variable = varied_row * K + column
            r_entries = []
            for p_row, p_value in p_rows:
                for q_row, q_value in q_rows:
                    scaled = 8 * p_value * q_value
                    if scaled.denominator != 1:
                        raise AssertionError("R differential did not scale to integers")
                    r_entries.append((_tensor_index(p_row, q_row, varied_row), scaled.numerator))
            sparse_columns[2][r_variable] = tuple(r_entries)

    sparse_rows = []
    for mode_columns in sparse_columns:
        mode_rows = {}
        for variable, entries in enumerate(mode_columns):
            for tensor_coordinate, coefficient in entries:
                mode_rows.setdefault(tensor_coordinate, []).append((variable, coefficient))
        sparse_rows.append({coordinate: tuple(entries) for coordinate, entries in mode_rows.items()})
    return sparse_columns, sparse_rows


def _clean(vector):
    return {index: value for index, value in vector.items() if value != 0}


def _add(left, right):
    result = dict(left)
    for index, value in right.items():
        result[index] = result.get(index, 0) + value
    return _clean(result)


def _scale(vector, scalar):
    return _clean({index: scalar * value for index, value in vector.items()})


def _subtract(left, right):
    return _add(left, _scale(right, -1))


def _max_abs(vector):
    return max((abs(value) for value in vector.values()), default=0)


class ExactLinearization:
    def __init__(self):
        self.walsh, self.factors = _build_factors()
        self.columns, self.rows = _build_scaled_differential(self.factors)
        self.diagonal_scales = (64, 16, 16)

    def forward(self, mode, vector):
        tensor = {}
        for variable, value in vector.items():
            for coordinate, coefficient in self.columns[mode][variable]:
                tensor[coordinate] = tensor.get(coordinate, 0) + coefficient * value
        return _clean(tensor)

    def transpose(self, mode, tensor):
        vector = {}
        mode_rows = self.rows[mode]
        for coordinate, value in tensor.items():
            for variable, coefficient in mode_rows.get(coordinate, ()):
                vector[variable] = vector.get(variable, 0) + coefficient * value
        return _clean(vector)

    def hessian_action(self, left_mode, right_mode, vector):
        return self.transpose(left_mode, self.forward(right_mode, vector))

    def sweep(self, vector):
        """Ordered P->Q->R implicit-differentiation action from Hessian blocks."""
        _, q_old, r_old = vector

        p_rhs = _add(
            self.hessian_action(0, 1, q_old),
            self.hessian_action(0, 2, r_old),
        )
        p_new = _scale(p_rhs, Fraction(-1, self.diagonal_scales[0]))

        q_rhs = _add(
            self.hessian_action(1, 0, p_new),
            self.hessian_action(1, 2, r_old),
        )
        q_new = _scale(q_rhs, Fraction(-1, self.diagonal_scales[1]))

        r_rhs = _add(
            self.hessian_action(2, 0, p_new),
            self.hessian_action(2, 1, q_new),
        )
        r_new = _scale(r_rhs, Fraction(-1, self.diagonal_scales[2]))
        return p_new, q_new, r_new

    def diagonal_hessian_residual(self):
        residual = 0
        for mode, scale in enumerate(self.diagonal_scales):
            for variable in range(MODE_DIM):
                observed = self.hessian_action(mode, mode, {variable: 1})
                expected = {variable: scale}
                residual = max(residual, _max_abs(_subtract(observed, expected)))
        return residual

    def hessian_symmetry_residual(self):
        residual = 0
        for left_mode in range(3):
            for right_mode in range(left_mode + 1, 3):
                reverse_columns = [
                    self.hessian_action(right_mode, left_mode, {variable: 1})
                    for variable in range(MODE_DIM)
                ]
                for right_variable in range(MODE_DIM):
                    forward_column = self.hessian_action(
                        left_mode, right_mode, {right_variable: 1}
                    )
                    for left_variable in range(MODE_DIM):
                        residual = max(
                            residual,
                            abs(
                                forward_column.get(left_variable, 0)
                                - reverse_columns[left_variable].get(right_variable, 0)
                            ),
                        )
        return residual


def _basis_vector(mode, variable):
    parts = [{}, {}, {}]
    parts[mode] = {variable: Fraction(1)}
    return tuple(parts)


def _vector_add(left, right):
    return tuple(_add(left[mode], right[mode]) for mode in range(3))


def _vector_subtract(left, right):
    return tuple(_subtract(left[mode], right[mode]) for mode in range(3))


def _vector_max_abs(vector):
    return max(_max_abs(part) for part in vector)


def _block_for_column(column):
    return column // (B * B)


def _row_is_in_column_block(row, column):
    block = _block_for_column(column)
    return block * B <= row < (block + 1) * B


def _tangent_vectors(linearization):
    vectors = []
    pivots = []
    for mode in (1, 2):
        for row in range(R_DIM):
            for column in range(K):
                if not _row_is_in_column_block(row, column):
                    continue
                variable = row * K + column
                source = _basis_vector(mode, variable)
                if mode == 1:
                    p_compensation = _scale(
                        linearization.hessian_action(0, 1, {variable: 1}),
                        Fraction(-1, 64),
                    )
                else:
                    p_compensation = _scale(
                        linearization.hessian_action(0, 2, {variable: 1}),
                        Fraction(-1, 64),
                    )
                tangent = (p_compensation, source[1], source[2])
                vectors.append(tangent)
                pivots.append((mode, variable))
    return vectors, pivots


def _normal_vectors():
    vectors = []
    pivots = []
    for variable in range(MODE_DIM):
        vectors.append(_basis_vector(0, variable))
        pivots.append((0, variable))
    for mode in (1, 2):
        for row in range(R_DIM):
            for column in range(K):
                if _row_is_in_column_block(row, column):
                    continue
                variable = row * K + column
                vectors.append(_basis_vector(mode, variable))
                pivots.append((mode, variable))
    return vectors, pivots


def compute_exact_certificate():
    linearization = ExactLinearization()

    idempotence_residual = 0
    trace = Fraction(0)
    for global_variable in range(PARAMETER_DIM):
        mode, local_variable = divmod(global_variable, MODE_DIM)
        source = _basis_vector(mode, local_variable)
        once = linearization.sweep(source)
        twice = linearization.sweep(once)
        idempotence_residual = max(
            idempotence_residual,
            _vector_max_abs(_vector_subtract(twice, once)),
        )
        trace += once[mode].get(local_variable, 0)

    tangents, tangent_pivots = _tangent_vectors(linearization)
    tangent_fixed_residual = 0
    for tangent in tangents:
        tangent_fixed_residual = max(
            tangent_fixed_residual,
            _vector_max_abs(_vector_subtract(linearization.sweep(tangent), tangent)),
        )

    normals, normal_pivots = _normal_vectors()
    normal_killed_residual = 0
    p_input_basis_killed = 0
    for index, normal in enumerate(normals):
        residual = _vector_max_abs(linearization.sweep(normal))
        normal_killed_residual = max(normal_killed_residual, residual)
        if index < MODE_DIM and residual == 0:
            p_input_basis_killed += 1

    cross_block_q = _basis_vector(1, 4 * K)
    cross_block_r = _basis_vector(2, 4 * K)
    missing_joint = _vector_add(
        _basis_vector(0, 8 * K),
        _vector_add(_basis_vector(1, 8 * K), _basis_vector(2, 8 * K)),
    )

    tangent_pivot_set = set(tangent_pivots)
    normal_pivot_set = set(normal_pivots)
    direct_sum = len(tangent_pivots) + len(normal_pivots)
    complementary_pivots = tangent_pivot_set.isdisjoint(normal_pivot_set)

    return {
        "dimensions": {
            "b": B,
            "L": L,
            "ell": ELL,
            "r": R_DIM,
            "k": K,
            "mode_dimension": MODE_DIM,
            "parameter_dimension": PARAMETER_DIM,
        },
        "walsh_values": tuple(sorted({entry for row in linearization.walsh for entry in row})),
        "scaled_hessian_diagonal": linearization.diagonal_scales,
        "hessian_diagonal_residual": linearization.diagonal_hessian_residual(),
        "hessian_symmetry_residual": linearization.hessian_symmetry_residual(),
        "standard_basis_checked": PARAMETER_DIM,
        "idempotence_residual": idempotence_residual,
        "trace": trace,
        "tangent_count": len(tangents),
        "tangent_fixed_residual": tangent_fixed_residual,
        "tangent_unique_qr_pivots": len(tangent_pivot_set) == len(tangent_pivots),
        "normal_count": len(normals),
        "normal_killed_residual": normal_killed_residual,
        "normal_unique_coordinate_pivots": len(normal_pivot_set) == len(normal_pivots),
        "p_input_basis_killed": p_input_basis_killed,
        "direct_sum_dimension": direct_sum if complementary_pivots else -1,
        "rank": len(tangents),
        "nullity": len(normals),
        "range_equals_tangent": complementary_pivots and tangent_fixed_residual == 0 and normal_killed_residual == 0,
        "kernel_equals_normal_complement": complementary_pivots and tangent_fixed_residual == 0 and normal_killed_residual == 0,
        "minimal_polynomial": "x(x-1)" if idempotence_residual == 0 and tangents and normals else "unresolved",
        "extra_jordan_chain": not (idempotence_residual == 0 and tangents and normals),
        "cross_block_q_residual": _vector_max_abs(linearization.sweep(cross_block_q)),
        "cross_block_r_residual": _vector_max_abs(linearization.sweep(cross_block_r)),
        "missing_joint_linear_residual": _vector_max_abs(linearization.sweep(missing_joint)),
        "sequential_order_audited": p_input_basis_killed == MODE_DIM and trace == 256,
    }


def main():
    certificate = compute_exact_certificate()
    for key, value in certificate.items():
        print(f"{key}={value}")


if __name__ == "__main__":
    main()
