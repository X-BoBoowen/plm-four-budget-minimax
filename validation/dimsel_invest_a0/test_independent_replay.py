from fractions import Fraction as F

from independent_replay import (
    all_counts,
    asymmetric_witness,
    chart_certificate,
    check_chart,
    leading_principal_minors,
)


def test_denominator_three_four_category_grid_has_twenty_counts():
    counts = all_counts(3, 4)
    assert len(counts) == 20
    assert len(set(counts)) == 20
    assert all(sum(k) == 3 and min(k) >= 0 for k in counts)


def test_independent_chart_replay_covers_three_regions_exactly():
    examples = (
        ((F(11, 20), F(3, 20), F(3, 20), F(3, 20)), "dominant"),
        ((F(3, 10), F(7, 25), F(23, 100), F(19, 100)), "balanced"),
        ((F(2, 5), F(8, 25), F(3, 20), F(13, 100)), "split"),
    )
    for p, expected in examples:
        name, law = chart_certificate(p)
        assert name == expected
        audit = check_chart(p, law)
        assert audit["weight_sum"] == 1
        assert audit["minimum_weight"] >= 0
        assert audit["moment_residual"] == ((F(0),) * 3,) * 3


def test_balanced_chart_dangerous_boundary_is_nonnegative():
    # p2=1/6 makes one boundary weight zero; the dangerous mixed weight stays positive.
    p = (F(2, 5), F(1, 3), F(1, 6), F(1, 10))
    name, law = chart_certificate(p)
    assert name == "balanced"
    audit = check_chart(p, law)
    assert audit["minimum_weight"] == 0
    assert audit["moment_residual"] == ((F(0),) * 3,) * 3


def test_asymmetric_full_dimensional_witness_has_twenty_losses_and_ratio_one_fifth():
    witness = asymmetric_witness()
    assert len(witness["losses"]) == 20
    assert witness["numerator"] == F(17783, 88000)
    assert witness["variance"] == F(17783, 17600)
    assert witness["ratio"] == F(1, 5)
    assert all(value > 0 for value in leading_principal_minors(witness["gram"]))


def test_asymmetric_witness_has_exactly_four_active_minimizers():
    witness = asymmetric_witness()
    minimizers = [count for count, loss in witness["losses"] if loss == witness["numerator"]]
    assert set(minimizers) == {
        (3, 0, 0, 0),
        (2, 1, 0, 0),
        (2, 0, 1, 0),
        (2, 0, 0, 1),
    }
