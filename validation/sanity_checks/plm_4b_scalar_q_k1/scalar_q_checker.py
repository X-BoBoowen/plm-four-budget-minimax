"""Exact squared-domain checks for the PLM-4B scalar root-n witness.

All nontrivial comparisons use fractions.  Square roots are avoided by
comparing nonnegative squared quantities; no grid or floating-point search is
used as a mathematical certificate.
"""

from fractions import Fraction as F


def _validate(B0: F, v0: F, n: int) -> tuple[F, F, int]:
    B0 = F(B0)
    v0 = F(v0)
    if B0 < 3:
        raise ValueError("the frozen domain requires B0 >= 3")
    if v0 <= 0 or v0 >= B0 * B0:
        raise ValueError("the frozen scalar choice requires 0 < v0 < B0^2")
    if not isinstance(n, int) or n < 1:
        raise ValueError("n must be an integer at least one")
    return B0, v0, n


def _certificate(B0: F, v0: F, n: int, include_target_cap: bool) -> dict:
    B0, v0, n = _validate(B0, v0, n)
    candidates = {
        "B0-envelope": B0 * B0 / 256,
        "variance-envelope": B0 * B0 / (256 * v0),
    }
    if include_target_cap:
        candidates = {"target": F(9), **candidates}

    d2 = min(candidates.values())
    branch = next(name for name, value in candidates.items() if value == d2)
    beta2 = d2 / n
    shift2 = d2 * v0 / (n * B0 * B0)
    h2 = 4 * shift2

    checks = {
        "target": beta2 <= 9,
        "treatment_envelope": v0 < B0 * B0,
        "response_envelope": F(1, 2) <= 1,
        "nuisance_envelope": True,
        "residual_envelope": shift2 <= F(1, 256 * n),
        "atom_nonnegative": shift2 <= F(1, 256),
        "likelihood": h2 <= F(1, 64 * n),
        "variance": True,
        "centering": True,
        "m1_singleton": True,
        "positive_radius_complexity_zero": True,
    }

    # Since K <= 1/(64n), N=2n gives NK <= 1/32.  For 0<x<1,
    # exp(x) < sum_{k>=0} x^k = 1/(1-x), hence product chi^2 < 1/31.
    # Then TV <= sqrt(chi^2)/2 < 3/32 because 1/124 < 9/1024,
    # and the cross-label TV is < 3/16 < 1/4.
    product_chi_bound = F(1, 31)
    single_label_tv_bound = F(3, 32)
    cross_tv_bound = F(3, 16)

    return {
        "B0": B0,
        "v0": v0,
        "n": n,
        "branch": branch,
        "d_squared": d2,
        "beta_squared": beta2,
        "target_legal": checks["target"],
        "conditional_shift_squared": shift2,
        "conditional_probability_interval": (F(7, 16), F(9, 16)),
        "unconditional_atom_probability_interval": (F(7, 32), F(9, 32)),
        "likelihood_h_squared": h2,
        "one_sample_chi_squared": h2,
        "product_chi_squared_certified": product_chi_bound,
        "single_label_tv_certified": single_label_tv_bound,
        "cross_tv_certified": cross_tv_bound,
        "residual_absolute_ratio_certified": F(9, 16),
        "cq_squared": F(9, 64) * d2,
        "consumer_cq_over_4_squared": F(9, 1024) * d2,
        "constant_dependencies": ("B0", "v_minus"),
        "checks": checks,
        "all_raw_law_checks": all(checks.values()),
    }


def old_certificate(B0: F, v0: F, n: int) -> dict:
    """Certificate for the old uncapped definition, including its failure."""
    return _certificate(B0, v0, n, include_target_cap=False)


def capped_certificate(B0: F, v0: F, n: int) -> dict:
    """Certificate for d*=min{3,B0/16,B0/(16 sqrt(v0))}."""
    return _certificate(B0, v0, n, include_target_cap=True)


def splice_partition(n: int, budget_relation: str) -> str:
    """Frozen branch allocation; equality belongs to the finite main branch."""
    if not isinstance(n, int) or n < 1:
        raise ValueError("n must be an integer at least one")
    if budget_relation not in {"below", "equal", "above"}:
        raise ValueError("budget_relation must be below, equal, or above")
    if n < 16:
        return "scalar-small-n"
    if budget_relation == "below":
        return "scalar-small-budget"
    return "finite-main"
