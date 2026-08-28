from fractions import Fraction

import numpy as np

from dimsel_k0 import (
    categorical_covariance,
    certificate_for_ordered,
    count_vectors,
    exact_moment_residual,
    exact_ratio_certificate,
    lower_witnesses,
    heuristic_falsifier,
    moment_affine_dimension,
    is_psd_rational,
    solve_dual_sdp,
)


def test_four_category_denominator_three_has_twenty_counts():
    counts = count_vectors(3, 4)
    assert len(counts) == 20
    assert len(set(counts)) == 20
    assert all(sum(k) == 3 and min(k) >= 0 for k in counts)


def test_face_counts_never_select_an_absent_category():
    counts = count_vectors(3, 4, active=(0, 1))
    assert len(counts) == 4
    assert all(k[2] == k[3] == 0 for k in counts)


def test_two_point_equality_certificate_is_exactly_one_fifth():
    p = tuple(map(Fraction, ("5/6", "1/6", "0", "0")))
    gram = ((Fraction(1),),)
    cert = exact_ratio_certificate(p, gram, active=(0, 1))
    assert cert["numerator"] == Fraction(1, 36)
    assert cert["variance"] == Fraction(5, 36)
    assert cert["ratio"] == Fraction(1, 5)
    assert len(cert["losses"]) == 4


def test_uniform_regular_tetrahedron_ratio_is_one_ninth():
    p = (Fraction(1, 4),) * 4
    gram = (
        (Fraction(1), Fraction(1, 2), Fraction(1, 2)),
        (Fraction(1, 2), Fraction(1), Fraction(1, 2)),
        (Fraction(1, 2), Fraction(1, 2), Fraction(1)),
    )
    cert = exact_ratio_certificate(p, gram)
    assert len(cert["losses"]) == 20
    assert cert["numerator"] == Fraction(1, 24)
    assert cert["variance"] == Fraction(3, 8)
    assert cert["ratio"] == Fraction(1, 9)


def test_exact_psd_checker_distinguishes_indefinite_matrix():
    assert is_psd_rational(((Fraction(1), Fraction(1)), (Fraction(1), Fraction(1))))
    assert not is_psd_rational(((Fraction(1), Fraction(2)), (Fraction(2), Fraction(1))))


def test_covariance_uses_three_edge_coordinates():
    p = (Fraction(1, 4),) * 4
    matrix = categorical_covariance(p)
    assert matrix[0][0] == Fraction(3, 16)
    assert matrix[0][1] == Fraction(-1, 16)
    assert len(matrix) == len(matrix[0]) == 3


def test_dual_sdp_recovers_uniform_regular_upper_value():
    result = solve_dual_sdp(np.array([0.25, 0.25, 0.25, 0.25]))
    assert result["status"] in {"optimal", "optimal_inaccurate"}
    assert abs(result["value"] - 1 / 9) < 2e-6
    assert abs(sum(result["alpha"]) - 1) < 1e-6
    assert result["dual_psd_residual"] > -2e-6


def test_three_exact_charts_have_zero_moment_residual():
    examples = (
        tuple(map(Fraction, ("11/20", "3/20", "3/20", "3/20"))),
        tuple(map(Fraction, ("2/5", "8/25", "3/20", "13/100"))),
        tuple(map(Fraction, ("3/10", "7/25", "23/100", "19/100"))),
    )
    assert [certificate_for_ordered(p)["chart"] for p in examples] == [
        "dominant",
        "split",
        "balanced",
    ]
    for p in examples:
        certificate = certificate_for_ordered(p)
        assert sum(weight for _, weight in certificate["law"]) == 1
        assert all(weight >= 0 for _, weight in certificate["law"])
        assert len(certificate["law"]) <= 7
        assert exact_moment_residual(p, certificate["law"]) == (
            (Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(0), Fraction(0), Fraction(0)),
            (Fraction(0), Fraction(0), Fraction(0)),
        )


def test_exact_charts_cover_ordered_rational_grid():
    checked = 0
    denominator = 36
    for k3 in range(1, denominator):
        for k2 in range(k3, denominator):
            for k1 in range(k2, denominator):
                k0 = denominator - k1 - k2 - k3
                if k0 < k1:
                    continue
                p = tuple(Fraction(k, denominator) for k in (k0, k1, k2, k3))
                certificate = certificate_for_ordered(p)
                assert all(weight >= 0 for _, weight in certificate["law"])
                assert exact_moment_residual(p, certificate["law"]) == (
                    (Fraction(0), Fraction(0), Fraction(0)),
                    (Fraction(0), Fraction(0), Fraction(0)),
                    (Fraction(0), Fraction(0), Fraction(0)),
                )
                checked += 1
    assert checked > 100


def test_moment_matrices_have_full_symmetric_affine_dimension():
    assert moment_affine_dimension((Fraction(1, 4),) * 4) == 6


def test_frozen_lower_families_have_exact_twenty_loss_replays():
    witnesses = lower_witnesses()
    assert set(witnesses) == {"embedded", "dominant_tetrahedron", "two_level", "asymmetric"}
    assert witnesses["embedded"]["ratio"] == Fraction(1, 5)
    for name in ("dominant_tetrahedron", "two_level", "asymmetric"):
        assert len(witnesses[name]["losses"]) == 20
        assert witnesses[name]["ratio"] == Fraction(1, 5)
    assert witnesses["dominant_tetrahedron"]["gram_positive_definite"]
    assert not witnesses["two_level"]["gram_positive_definite"]
    assert witnesses["asymmetric"]["gram_positive_definite"]


def test_falsifier_reports_solver_residuals_without_promoting_nonhits():
    summary = heuristic_falsifier(random_samples=4, seed=20260813)
    assert summary["arithmetic"] == "HEURISTIC_FLOAT_PLUS_EXACT_REPLAY"
    assert summary["strict_counterexamples_promoted"] == 0
    assert summary["search_nonhit_is_proof"] is False
    assert summary["mass_instances"] >= 12
    assert summary["max_solver_value"] < Fraction(1, 5) + Fraction(1, 10**6)
    assert summary["minimum_solver_psd_residual"] > -1e-6


def test_extreme_one_small_mass_reports_solver_status_instead_of_crashing():
    p = np.array([5.13662083e-10, 4.58694936e-7, 8.16386495e-3, 0.0])
    p[-1] = 1 - p[:-1].sum()
    result = solve_dual_sdp(p)
    assert result["status"] in {"optimal", "optimal_inaccurate"}
    assert np.isfinite(result["value"])
    assert result["solver"] in {"CLARABEL", "SCS"}
