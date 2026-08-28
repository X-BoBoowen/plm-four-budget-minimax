# DIMSEL-K0 theorem-level collision matrix

| Field | DIMSEL-K0 theorem | Governing source | Approximate Caratheodory | Type quantization / apportionment | Balanced/matrix rounding | Kernel quadrature / coresets |
|---|---|---|---|---|---|---|
| native input | finite distribution/support in `R^3` | same | points in a normed space | probability vector/table | inclusion vector/table | kernel pool or weighted ERM data |
| output | three support points, repetition allowed, equal weights | general data selector | sparse convex combination, usually flexible weights | denominator type / rounded allocation | binary or quota-balanced sample | positive quadrature weights / trimmed coreset |
| target | Euclidean mean | regression/data-selection error | convex-hull norm error | scalar distortion or quotas | discrepancy/balance | RKHS integration or ERM objective |
| normalization | source variance `tr(GM)` | same native quantity | radius/norm | `L_p`, KL or communication rate | coordinate/table scale | kernel variance/objective sensitivity |
| quantifier | every finite `P` in dimension 3 | cell left open | ambient/cardinality bounds | every simplex point under different loss | feasibility conditions | fixed pool or coreset assumptions |
| conclusion | exact `R_3<=1/5`, attained by full-dimensional rational examples | no `F(3,3)` value | approximation rate | no `M/5` Loewner law | no target-centred `M/5` law | no equal-weight three-count law |
| central bridge | three-chart exact CD4 equality plus category splitting | support reduction | separation/convex geometry | nearest/unbiased type | dependent rounding | convex-geometric quadrature or sensitivity trimming |
| direct implication | — | no | no | no | no | no |

## Dangerous-collision tests

1. **Governing-source specialization.**  Proposition 2 produces the
   four-category problem but does not solve its covariance domination; the
   exact value is not a parameter substitution in a source theorem.
2. **Approximate-Caratheodory substitution.**  Arbitrary convex weights do
   not satisfy the equal-weight denominator-three native output.  Ambient
   norm bounds do not imply a distribution-relative sharp constant.
3. **Scalar-to-matrix promotion.**  Coordinatewise variance, trace or scalar
   MSE does not imply `S<=M/5`; no such promotion is made.
4. **Unbiased rounding.**  CD4 allows and sometimes needs bias.  Marginal
   preservation plus negative correlation does not automatically control the
   full target-centred matrix with the sharp factor.
5. **Quadrature/coreset reduction.**  Flexible positive weights, random fixed
   pools, objective sensitivities or no-repetition subsets change the native
   access and conclusion.
6. **PLANARSEL identity.**  The split chart lifts one planar certificate, but
   the complete upper theorem also needs genuinely four-category dominant and
   balanced charts; the minimax matrix has dimension three and affine moment
   dimension six.  This is not PLANARSEL-K3 or continued planar `n>=5`
   casework.

## Verdict

`NO DIRECT THEOREM COLLISION LOCATED — NOT A NOVELTY CLAIM`.

The result is not classified as a standard corollary of the inspected
primary theorems.  Novelty credit remains zero pending a separately
authorized, publication-grade audit.

