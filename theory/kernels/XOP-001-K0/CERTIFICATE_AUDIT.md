# XOP-001-K0 Certificate Audit

## Claim-by-claim status

| Claim | Certificate | Boundary cases | Independent check | Counterexample attempt | Status |
|---|---|---|---|---|---|
| K1: `C<=m rho` for `m<=n` | Hermite-chaos expansion and coordinate orthonormality | `m=1`, `m=n`, `m<n` | Gaussian maximal correlation | Nonlinear measure-preserving rearrangement loses first-chaos weight | Proved |
| K1 equality | Equality at chaos order one; covariance gives `QQ^T=I_m` | Almost-sure rather than everywhere equality | Direct evaluation of `QZ` | Any higher-chaos mass creates strict loss | Proved |
| K2: no locally Lipschitz pushforward for `m>n` | Hausdorff-dimension/volume argument on compact balls | Obstruction vanishes at `m=n` | Area-formula route | Space-filling map escapes only by losing local Lipschitzness | Proved under stated regularity |
| K3: measurable feasibility for all `n,m` | Explicit binary digit partition | Dyadic null-set convention | Nonatomic Borel probability isomorphism | Dimension-counting objection fails without regularity | Proved |
| K4 spectral upper | `A_1<=n`, higher eigenvalues at most `rho^2` | Requires `0<rho<1` | Ky Fan compression view | Digit splitting remains below the upper sequence target | Proved |
| K4 nonattainment | Bessel equality would make an independent Gaussian complement measurable in `Z` | Uses `m>n` | Joint-Gaussian factor rank | Second chaos cannot repair `A_1=n` contradiction | Proved |
| K4 uniform deficit | Compactness of first-two-chaos truncation plus quadratic-polynomial Gaussian obstruction | Fixed `n,m,rho`; no uniform formula across parameters | Moment-generating-function audit | A near-bound sequence would converge to impossible `m` linear Gaussians | Proved, nonconstructive |
| K4 lower limiting sequence | Bit permutation preserving `K` leading bits | Infinite precision; no regularity | Weak-to-strong action of compact `T_rho` | Only authorized `n=1,m=2` falsifier instantiates it | Proved |
| Exact K4 optimum | No certificate | All `m>n` | None | Authorized falsifier does not decide it | Unresolved |

## Quantifier audit

1. K1 quantifies over every Borel feasible map and characterizes all equality cases modulo null sets.
2. K2 quantifies only over locally Lipschitz maps and is not used to modify the measurable source class.
3. K3 proves existence, not optimality or representability by a finite architecture.
4. K4.3 states existence of a positive deficit separately for each fixed `(n,m,rho)`; it does not state a computable or parameter-uniform deficit.
5. K4.4 states convergence of a sequence and therefore a lower bound on a supremum; it does not claim attainment.

## Assumption-leakage audit

- No approximate distribution metric was introduced.
- No decoder, inverse, or randomized learner was introduced.
- No local Lipschitz assumption was used outside the conditional K2 statement.
- No finite precision was silently imposed on the measurable construction.
- No observed non-hit was treated as a proof.

## Failure and solver audit

No enumerator, numerical optimizer, or external solver was used. Therefore there is no timeout or solver failure that could be confused with mathematical infeasibility. The unresolved exact supremum is recorded as unresolved.

## Required boundary matrix

| Boundary | Audited consequence |
|---|---|
| `n=1,m=1` | K1 gives `inf L=2(1-rho)`; the equality maps are `h(z)=z` and `h(z)=-z` modulo null sets |
| `n=1,m=2` | K2 makes the locally Lipschitz feasible subclass empty; K3 and the authorized falsifier give exact measurable feasibility; K4 gives `rho<=sup C<rho+rho^2` |
| `m=n-1` | For `n>=2`, K1 gives all orthonormal-row projections and `inf L=2(n-1)(1-rho)` |
| `m=n` | K1 gives the orthogonal maps and no identified orientation |
| `m=n+1` | K2–K4 apply with `n rho<=sup C<n rho+rho^2` |
| `rho->0` | K1's optimum correlation tends to zero. K4's spectral upper bound is `O(rho)`, so the overcomplete supremum also tends to zero |
| `rho->1` | K1's minimum loss tends to zero. For any fixed feasible measurable `h`, strong continuity of `T_rho` gives `C_rho(h)->m`; hence the overcomplete supremum tends to `m` and its infimum loss tends to zero. No endpoint attainment claim is made from an interior theorem |
| Measurable but nonregular | K3 proves feasibility and the falsifier exhibits infinite-precision instability |
| Degenerate/empty subclasses | The full measurable class is never empty for positive `n,m`; the locally Lipschitz subclass is empty precisely in the K2 overcomplete direction covered here |

## If a certificate is wrong, the most likely failure location

- K1: an equality claim would fail only if a centered first-chaos characterization or the joint covariance implication were misapplied; both are written explicitly in K1.
- K2: the vulnerable point would be promoting local Lipschitzness to a Lipschitz bound on compact balls; the finite-cover and segment-subdivision step records the needed compactness argument.
- K3: the vulnerable point would be binary-expansion ambiguity; it is confined to a null set with a fixed Borel convention.
- K4.3: the most delicate step is closure of Gaussian laws inside the finite first-two-chaos space. Strong `L2` convergence supplies law convergence, and the moment-generating-function argument eliminates every nonzero quadratic part.
- K4.4: the most delicate step is the extra coordinates' vanishing OU correlation. Weak convergence alone would not suffice; compactness of `T_rho` on centered Gaussian `L2` supplies the required strong image convergence.

## Paper-level certificate audit

The proved pieces do not clear the authorized signal bar:

- K1 is an immediate OU spectral calculation with a linear equality case.
- K2 and K3 expose a known regularity divide between geometric maps and arbitrary measurable probability-space encodings.
- K4 supplies strict nonsharp bounds but no exact extremal value, useful stable optimizer, or sharp ML design consequence.
- Making the object relevant to ordinary neural representations would require changing the source problem by adding regularity or approximation structure.

The certificate audit therefore supports a terminal kill rather than a positive mechanism signal.

