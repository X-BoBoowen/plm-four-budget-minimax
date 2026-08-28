# PLANARSEL-K0 adversarial proof audit

## A. Global reduction implication audit

1. Write the full loss as a convex combination of the strictly convex
   functions `x -> ||x-z||^2` over `z in supp(P)`.
2. Source Proposition 2 returns `Q` on at most three **original** atoms with
   the same unique minimizer.  For squared loss this minimizer is the mean,
   so `mu_Q=mu_P`; its minimum is its variance, so `V_Q<=V_P`.
3. Since `supp(Q) subset supp(P)`, every three-selection from `Q` is also
   available for `P`; hence `delta_3(P)<=delta_3(Q)`.
4. If `V_Q>0`, the two inequalities have the correct joint direction:
   `delta_3(P)/V_P <= delta_3(Q)/V_Q`.
5. If `V_Q=0`, its sole support point equals the common mean and is selectable
   from `P`, so `delta_3(P)=0`; the desired inequality holds separately.

This argument is pointwise in `P`.  It never assumes compactness or
attainment and therefore covers rare atoms escaping to infinity.

## B. Triangle/Gram implication audit

For a noncollinear reduced triple, translate vertex zero to the origin and
let the other two edge vectors form a matrix `A`, with `G=A^T A`.  If
`p=(p_1,p_2)` then direct expansion gives

```math
V=\operatorname{tr}(GM(p)),\qquad
M(p)=\operatorname{diag}(p)-pp^\top.
```

For a denominator-three empirical vector `q`, its squared error is
`tr(G(q-p)(q-p)^T)`.  Thus any nonnegative distribution on feasible `q`
satisfying

```math
\mathbb E[(q-p)(q-p)^\top]=M(p)/5
```

has average error `V/5` for **every** PSD `G`; at least one support point of
that certificate has error no greater than the average.  The certificate
weights randomize only the proof.  The chosen data sequence itself is an
ordinary unweighted deterministic count triple.

## C. Regime-I arithmetic (`p_0>=4/9`)

The three weights `(9p_0-4,9p_1,9p_2)/5` are nonnegative and sum to one.
The supported edge-coordinate points are `(0,0),(1/3,0),(0,1/3)`.  Their
raw moments are

```math
E q=(3p_1/5,3p_2/5),
E q_1^2=p_1/5,
E q_2^2=p_2/5,
E q_1q_2=0.
```

Subtracting `p(Eq)^T+(Eq)p^T-pp^T` entrywise gives exactly `M(p)/5`.
No equality `Eq=p` is asserted or needed.

## D. Regime-II arithmetic (`p_0<4/9`)

Sorted masses imply `p_0>=1/3`.  Also
`p_1 >= (1-p_0)/2 > 5/18`, so all four displayed beta weights are
nonnegative.  Their sum is one.  Direct raw-moment calculation gives

```math
E q=((1+3p_1)/5,3p_2/5),
E q_1^2=3p_1/5,
E q_2^2=E q_1q_2=p_2/5.
```

Centering yields diagonal entries `(p_i-p_i^2)/5` and cross entry
`-p_1p_2/5`.  At `p_0=4/9`, Regime I has a zero first weight; no gap remains.

## E. Degenerate and small-support checks

| Attack | Resolution |
|---|---|
| `V=0` singleton | separated before division; selected mean is exact |
| two points | source one-dimensional theorem gives `R_3<=1/5`; the exact asymmetric witness attains it |
| three collinear points | same one-dimensional theorem; no invertible edge basis is invoked |
| noncollinear three points | both sorted-mass regimes exhaust the simplex |
| four or more points | source reduction is applied before any triangle argument; the reduced atoms remain selectable original points |
| an atom's mass tends to zero | theorem holds at every positive pre-limit mass; no zero-mass atom is retained at the limit |
| rare atom escapes with bounded variance | pointwise source reduction prevents any compactness dependence |
| irrational masses | all certificate coefficients are algebraic linear functions of the real masses; no approximation is needed |
| repetitions omitted by mistake | all count vectors explicitly sum to three and allow counts `0,1,2,3` |

## F. Counterexample attempts and falsifier cross-check

The strongest analytic attacks were anisotropic `G` approaching rank one,
nearly zero masses, obtuse/needle triangles, four-point support
discontinuity, and a cross-term chosen to make one grid direction expensive.
The matrix identity is uniform in PSD `G`, so none changes the trace bound.
The source reduction closes the extra-support attacks.

The pre-registered exact checks recover L1 `R_3=1/5`, L2 `R_3=1/5`, and L3
`R_3=1/6`.  The seeded `m=2,...,6` floating search found no value above
`1/5`; this non-hit is not used in the proof.

## G. Second-route audit

For fixed mass vector `p`, the Gram formulation is a finite max-min SDP after
normalizing `tr(GM(p))=1`.  A probability distribution over grid points with
error second moment `M(p)/5` is a feasible averaging/dual certificate: it
upper-bounds every primal `G` simultaneously.  Substituting the two explicit
bases verifies this dual certificate without optimizing over `G`.  This is a
second interpretation of the same algebra, not an independent all-`n`
proof; no strong-duality or minimax step is needed for the theorem.

## H. Most likely failure if the theorem were wrong

The only plausible fatal location is the source-reduction ratio direction:
one must combine a smaller numerator for `P` with a larger denominator for
`P`.  The displayed chain checks that direction explicitly, including
`V_Q=0`.  The next risk is confusing raw second moment with centered error
moment because the proof distribution is biased.  Both regimes were checked
using the full centering formula, symbolically and in exact rational tests.
No unresolved mathematical implication remains in the `F(2,3)` proof.

## I. What remains unresolved

The denominator-`n` covariance certificate with constant `1/(2n-1)` is
proved only in a corner mass regime.  No uniform certificate, extremal
classification, or sharp upper bound for all planar `n` is established.
This limitation affects paper-level terminal selection, not the correctness
of `F(2,3)=6/5`.
