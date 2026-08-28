from fractions import Fraction as F


def three_point(v0: F, L: F, m: F):
    p_plus = (v0 + m * m + L * m) / (2 * L * L)
    p_minus = (v0 + m * m - L * m) / (2 * L * L)
    p_zero = 1 - (v0 + m * m) / (L * L)
    mean = L * (p_plus - p_minus)
    second = L * L * (p_plus + p_minus)
    variance = second - mean * mean
    return p_minus, p_zero, p_plus, mean, second, variance


def main():
    # Known feasible interior fixture; all arithmetic is exact rational.
    B0, v0, L, M = F(3), F(1), F(3, 2), F(1, 8)
    for m in (-M, F(0), M):
        pm, p0, pp, mean, second, variance = three_point(v0, L, m)
        assert min(pm, p0, pp) >= 0
        assert pm + p0 + pp == 1
        assert mean == m
        assert second == v0 + m * m
        assert variance == v0
        assert L + abs(m) <= B0

    # Boundary fixture: v0=B0^2.  For every L<=B0 and M>0,
    # p0(M)>=0 would require L^2>=B0^2+M^2>B0^2, impossible.
    boundary_B0 = F(3)
    boundary_v0 = boundary_B0 * boundary_B0
    tested = 0
    violations = 0
    for L_num in range(1, 49):
        L = F(L_num, 16)
        if L > boundary_B0:
            continue
        for M_num in range(1, 17):
            M = F(M_num, 64)
            tested += 1
            p0 = 1 - (boundary_v0 + M * M) / (L * L)
            if p0 >= 0:
                violations += 1
    assert violations == 0

    print("K4 exact rational boundary diagnostic")
    print("interior fixture: PASS")
    print("boundary grid points:", tested)
    print("boundary points with p0>=0:", violations)
    print("analytic controller: if |u|<=B0 and E[u^2|X]=B0^2, then |u|=B0 a.s.;")
    print("mean zero gives both signs with probability 1/2; |pi+u|<=B0 forces pi=0.")
    print("evidence limit: the grid is diagnostic only; the displayed analytic implication controls.")


if __name__ == "__main__":
    main()
