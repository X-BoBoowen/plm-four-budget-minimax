# PLANARSEL-K1 theorem-level collision matrix

Target: for every real `p in Delta_2` and every integer `n>=2`, a distribution
on denominator-`n` count vectors, bias allowed, whose second moment centered
at `p` is at most `M(p)/(2n-1)` in Loewner order; equivalently the sharp
variance-normalized deterministic planar selector.

| Lineage | probability/count object | biased? | repetition | guarantee / normalization | constant and all-`n` | Directly gives (CD)? |
|---|---|---:|---:|---|---|---:|
| Hanneke et al. 2025 | repeated support sequence / denominator-`n` counts | deterministic | yes | scalar squared error divided by target variance | lower `1/(2n-1)`, upper `1/n`; all `n` | **No; ancestor/open problem.** |
| Tinarrage 2026 | denominator-`n` barycenters of simplex vertices | deterministic | yes | Euclidean covering radius / enclosing radius | sharp covering constant; all `n,d` | **No; wrong normalization near concentrated masses.** |
| Chauvet--Ruiz-Gazen pivotal sampling | fixed-size sample indicators with prescribed inclusion probabilities | unbiased HT | no | scalar estimator variance <= multinomial variance | factor no sharper than target in general; all sample sizes | **No.** |
| Gandhi / Chekuri--Vondrak--Zenklusen | binary dependent rounding in assignment/matroid polytopes | unbiased | no | marginals, negative correlation, Chernoff tails | no target `2n-1` matrix factor | **No.** |
| Ageev--Sviridenko pipage | deterministic integral vertex of assignment relaxation | n/a | no | problem-specific objective approximation | no covariance constant | **No.** |
| Deville--Tille cube / controlled rounding | fixed-size indicator/table rounding with balance equations | usually unbiased | no | exact/approximate auxiliary-total balance | no universal target-covariance constant | **No.** |
| Grimmett / Golz et al. / Correa et al. apportionment | integer seats summing to house size | unbiased in expectation | count allocation | quota, house/population/correlation monotonicity | all house sizes, but no quadratic sharp factor | **No.** |
| Loonis--Mary determinantal designs | subset indicators with prescribed marginals | unbiased HT | no | exact design-dependent variance/MSE | kernel-dependent; no `2n-1` all-mass result | **No.** |
| Half-population multivariate hypergeometric | counts from `n` draws out of `2n` labeled balls | unbiased | category repetition | matrix covariance exactly `M(p)/(2n-1)` | all `n`, only `p in Gamma_{2n}` | **Yes only in K1's labeled arithmetic subregime; standard fact.** |

## Strongest collision attacks

1. **"Pivotal beats multinomial."**  Beating `M/n` is not enough: K1 needs
   `M/(2n-1)`.  The theorem does not give this universal factor, and its
   native HT variables depend on supplied population units.
2. **"Dependent rounding is negatively correlated."**  Negative
   off-diagonal covariances plus coordinate bounds do not imply the target
   `2x2` Loewner determinant.  More decisively, those methods preserve the
   mean, whereas K1 proves unbiasedness impossible when a mass is below
   `1/(2n)`.
3. **"Apportionment already rounds probability vectors."**  It supplies
   quota and expectation guarantees but does not minimize the target-centered
   matrix MSE or state `2n-1`.
4. **"Hypergeometric sampling already gives the K1 theorem."**  It gives the
   exact finite-population regime only when every `2np_i` is integral.  The
   arbitrary-real-mass biased interpolation remains the unresolved bridge.
5. **"Routine SDP duality is the result."**  The minimax equivalence is
   standard and receives no paper-level credit; it only identifies the correct
   object and makes the structural partial reusable.

## Verdict

`NO DIRECT ALL-MASS (CD) COLLISION LOCATED; ALL CERTIFIED K1 INGREDIENTS ARE
STANDARD OR PARTIAL, SO NO NOVELTY CREDIT IS CLAIMED.`
