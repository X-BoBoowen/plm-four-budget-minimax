# DIMSEL-K0 targeted primary-source ledger

Cutoff: `2026-08-13`.  The K0/K1/K2 ledgers and their full texts are inherited;
this round inspected two new primary full texts, below the frozen cap of
twelve.  Search non-hit gives no novelty credit.

## Governing primary sources

| ID | Source | Controlling content | DIMSEL use |
|---|---|---|---|
| D-PS-00 | Hanneke, Moran, Shlimovich, Yehudayoff, **Data Selection for ERMs**, COLT 2025, [PMLR full text](https://proceedings.mlr.press/v291/hanneke25a.html). | Defines the equal-weight data-selection object, proves the support reduction and the known fixed-dimension bounds. | Proposition 2 supplies the at-most-four-atom reduction; no novelty credit. |
| D-PS-01 | Same authors, **Open Problem: Data Selection for Regression Tasks**, COLT 2025, [PMLR full text](https://proceedings.mlr.press/v291/hanneke25e.html). | Publicly asks for the sharp fixed-`d,n` quantity and records the low-/high-dimensional gap. | Establishes the source-supported open cell, not the solution. |

## New primary full texts inspected

| ID | Source and full text | Exact theorem object | Field-level comparison |
|---|---|---|---|
| D-PS-02 | Satoshi Hayakawa, **Convex-Geometric Error Bounds for Positive-Weight Kernel Quadrature**, arXiv:2605.05705 (2026), [full HTML](https://arxiv.org/html/2605.05705v1). | Positive-weight kernel quadrature chosen from a fixed random pool; convex-geometric/RKHS error bounds, including dimension-sensitive rates. | Weights are arbitrary positive convex weights rather than three equal repeated selections.  The target is RKHS quadrature error, not the categorical target-centred Loewner inequality `S<=M/5`.  It neither states nor directly implies `F(3,3)=6/5`. |
| D-PS-03 | Faruk Alpay and Taylan Alpay, **Deterministic Coreset Construction via Adaptive Sensitivity Trimming**, arXiv:2508.18340 (2025), [full HTML](https://arxiv.org/html/2508.18340v1). | Removes low-sensitivity points and assigns a common data-dependent weight to the retained subset to approximate an ERM objective. | No fixed three-selection count lattice, no exact mean target, no repetition model and no variance-relative matrix certificate.  It is not a direct corollary route.  Because its concise proof requires a separate reliability audit, it is not used to support any mathematical claim here. |

## Inherited closest theorem families

- Tinarrage 2026 and approximate Caratheodory results control convex-hull
  approximation in ambient norms, generally with arbitrary or constructed
  weights; they do not give the sharp distribution-relative one-fifth factor.
- Probability-type quantization (Reznik 2011; Babu--Kumar--Vatedka 2025)
  controls scalar lattice distance or unbiased scalar MSE, not full
  `M(p)`-relative Loewner order.
- Balanced/dependent sampling and matrix rounding (Deville--Tillé,
  Doerr et al., Tripet--Tillé, Gandhi et al.) impose marginals, quotas or
  discrepancy constraints.  None of their inspected theorems gives the
  biased target-centred four-category certificate.
- Cubature and kernel quadrature allow nonuniform weights or different access
  models.  Their moment matching is not the same native selector.
- Apportionment gives quota and marginal guarantees on categorical counts;
  exact marginal unbiasedness is neither necessary nor sufficient for CD4.

## Current/forward citation check

Targeted searches used the formulations `tetrahedral barycentric rounding`,
`simplex type lattice`, `covariance-scaled covering`, `denominator-three
empirical measure`, and `matrix moment domination`, plus 2025--2026 citation
and successor queries around the governing source.  No theorem with the same
input, equal-weight/repetition constraint, all-mass quantifier and exact
one-fifth conclusion was located.  This is explicitly a preliminary
no-direct-collision finding; it is not evidence of novelty or priority.

## Budget and reliability

- New primary full texts: `2/12`.
- Governing and previously audited texts: inherited, not recounted.
- No theorem claim relies on a search snippet, solver output or the Alpay--Alpay
  paper.
- A publication-grade citation-lineage audit remains future work and is not
  authorized by DIMSEL-K0.

