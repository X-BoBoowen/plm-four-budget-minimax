# Frozen Candidate-C2 theorem-field schema

Status: `FROZEN BEFORE ANY R1 NEW SEARCH`.

## Native field

- Data: two independent halves, each containing `n` iid tuples `(X,T,Y)`.
- Model: bounded partially linear conditional-mean model on a standard Borel
  covariate space; constant treatment-residual variance in `[v_-,v_+]`.
- Fixed tuple: `rho=(B0,v_-,v_+,c_rad)`, with `B0>=3`, `c_rad>0`.
- Access M1: public countably represented class pair, measurable evaluations,
  and exact declared budgets `(a,s,b,t) in [0,1]^4`.
- Q1 order: outer admissible-pair supremum, pair-specific Borel-rule infimum,
  then compatible-law supremum. A public pair may vary with `n` and budgets but
  is fixed before data and the hard label.
- Loss: expected absolute target error.
- Interior rate:
  `q+AB+M+O+P`, where `q=n^{-1/2}`, `A=a+s^2`, `B=b+t^2`,
  `M=(s min t)^2`, `O=t(a min t)`, and `P=s(b min s)`.
- Boundary: empty for `v_->B0^2`; parametric at `v_-=B0^2`; interior constants
  are pointwise in fixed `rho`.
- Explicit exclusions: no unknown-budget adaptation, common rule across public
  pairs, finite-oracle or polynomial-time guarantee, confidence interval,
  heteroskedastic theorem, causal target, or practical superiority.

## Atomic contribution claims

| ID | Frozen claim to audit |
|---|---|
| N1 | Full `q+AB+M+O+P` matching characterization. |
| N2 | Necessity of `O=t(a min t)`. |
| N3 | Necessity of `P=s(b min s)`. |
| N4 | O and P use different statistical channels, not formal symmetry. |
| N5 | On explicit legal rays O/P exceed `q+AB+M` by unbounded factors after suppressing q in the nuisance-dominated comparison. |
| N6 | Measurable public-pair outer-minimax upper closure. |
| N7 | All-budget and all-n characterization, including zero/equality cells. |
| N8 | Full class membership for every fixed positive `c_rad`. |
| N9 | Shared-envelope saturation boundary and empty/interior/saturation strata. |
| N10 | Four directional budgets cannot always be compressed into two aggregate nuisance errors without losing the sharp rate. |
| N11 | Exact extent to which the result resolves the Gu/COLT lineage open question. |
| N12 | Conceptual or design significance for ICLR readers. |

Every N1--N12 verdict must report closest theorem, exact overlap, exact
difference, importance of that difference, collision severity, and confidence.
