# CFP-1 theorem-level collision audit

Audit date: 2026-08-10  
Frozen definitions: `ideas/post_xop001_pivot/CANDIDATE_CARDS.md`  
Search accounting: 23 distinct primary full texts and 13 query groups, within preregistered caps  
Rule: a bounded-search non-hit never supplies novelty credit

## Field-level comparison

| Candidate | Our Target | Closest Theorem | Exact Assumptions | Exact Conclusion | What Remains | Is Difference Important? | Collision Verdict |
|---|---|---|---|---|---|---|---|
| CFP-1A | Matching minimax projection/sample boundary for native-grid detection of intrinsic-dimension-deficient laws, with independent random, predictable adaptive, and disclosed fixed probes | Meckes (2009) quantitative graphical projection pursuit, with Diaconis–Freedman (1984), sharp Cramér–Wold (2007), and Shao–Zhou (2010) | Meckes: a fixed finite cloud with normalized norm and geometric parameter \(B\), uniformly random direction, bounded-Lipschitz discrepancy; sharp Cramér–Wold: moment determinacy plus exact agreement on a qualifying direction set; Shao–Zhou: density | Most projections are approximately Gaussian with an explicit tail bound and exponential waiting-time consequence; exact random-direction equality identifies regular fixed laws | LeJEPA's 17-frequency statistic, a frozen intrinsic-dimension alternative class, joint \((M,N)\) minimax risk, and adaptive-versus-random matching bounds | Potentially important only as a full matching native-statistic theorem. The disclosed-slate exact witness is elementary, and the random approximate-blindness mechanism/scaling already has a mature theorem lineage. | `ADJACENT BUT MATERIAL GAP` for the full target; the central story has `STANDARD COROLLARY` risk and no novelty credit. |
| CFP-1B | Matching value of \(\inf_{h\in\mathcal H_{n,m}(L)}R_Q(h)\) for the actual 17-frequency sphere-averaged statistic | LeJEPA directional interpolation; KerJEPA Kummer-kernel identity; Gaussian Poincaré; adjacent Lipschitz generative limitations | LeJEPA requires smooth density/Sobolev directional regularity; KerJEPA concerns the continuous population EP/MMD object; Poincaré controls variances of Lipschitz Gaussian functions; generative lower bounds use other divergences/geometry | Each controls a component or a different metric; none inspected gives the frozen finite-grid Lipschitz variational optimum | A lower bound on all nonlinear Lipschitz maps for \(R_Q\), a matching construction, and proof that the \(L^2n\asymp m\) benchmark is the correct phase boundary | Yes, if true. But the finite grid is not uniformly interchangeable with continuous EP/MMD, and moment trace control alone does not establish the desired objective lower bound. | `UNRESOLVED AFTER BOUNDED SEARCH`; this is explicitly not novelty evidence. |
| CFP-1C | Matching practical \((N,M,T,\mathcal H)\) detection boundary for predictable encoders under fresh probes, including an intrinsic-dimension population margin | KerJEPA finite-batch/slice analysis; generic MMD learning; empirical sliced-Wasserstein process and Monte Carlo results | Bounded kernel or moment assumptions; fixed or uniformly controlled function/model classes; i.i.d. samples/directions; no native failure-class margin supplied | \(O(N^{-1})\) V-bias, \(M^{-1/2}\)-type slice error, and generic sample/model-class concentration or asymptotics | Proving \(\Delta_{n,m,L,Q}>0\) for the frozen failure class, handling optimization adaptation without future-probe access, and a matching low-resource construction | The combined result would matter, but generic stochastic terms are already covered. The material part is the unresolved CFP-1B population bridge plus another adaptive-learning obligation. | `ADJACENT BUT MATERIAL GAP`; the concentration-only residual is a `STANDARD COROLLARY`. |

## Candidate-specific adversarial findings

### CFP-1A

1. **Exact random probes:** under moment determinacy or density, a fixed non-Gaussian law cannot be exactly Gaussian along a positive-measure random direction set. Thus exact blindness must come from a disclosed-slate adversary, irregular laws outside the frozen class, or finite/approximate observation.
2. **Disclosed fixed probes:** for \(M\le n\), a rank-\(n\) Gaussian encoder can place the disclosed directions in its covariance-one subspace. This is elementary linear algebra and is not a paper-level theorem.
3. **Approximate random probes:** the qualitative phenomenon and quantitative exponential waiting-time mechanism are already present in Diaconis–Freedman and Meckes. Adding “SIGReg” without a genuinely new matching native minimax boundary would be relabeling.
4. **Residual target:** no credible matching upper/lower story was obtained for the broad frozen alternative class simultaneously in \((n,m,M,N,\eta)\), particularly for predictable adaptive direction selection.

### CFP-1B

1. Gaussian Poincaré yields \(\operatorname{tr}\operatorname{Cov}(h(X))\le nL^2\), so \(L^2n<m\) forces average variance deficit. This does not uniformly lower-bound a characteristic function at the fixed nonzero grid: characteristic-function values are not determined by variance without additional distributional structure.
2. The scaled rank-\(n\) linear Gaussian family gives a computable upper benchmark and an angular variance expansion, but it does not show optimality over nonlinear maps.
3. KerJEPA's continuous EP/MMD equivalence does not identify the zero set or infimum of the 17-frequency quadrature over the frozen map class. A uniform quadrature bridge would be a separate structural obligation.
4. The parameters \((n,m,L)\) alone do not currently supply a source-backed matching lower mechanism. Adding density, curvature, architecture, invertibility, or bi-Lipschitz restrictions after observing this problem would violate the freeze.

### CFP-1C

1. KerJEPA and generic kernel/sliced theory already supply the basic finite-batch and finite-projection error anatomy.
2. If the population margin \(\Delta_{n,m,L,Q}\) is assumed, the remaining statement is close to a standard uniform-concentration/martingale specialization and is below the intended paper floor.
3. If the margin must be proved, CFP-1C requires CFP-1B's unresolved nonlinear variational theorem. It then additionally requires a nontrivial predictable-adaptation bound and a matching online failure construction.
4. This is two central breakthroughs, not a bounded single-mechanism program. Restricting post hoc to linear Gaussian encoders would convert it into a covariance/random-matrix sanity result and change the frozen instance class.

## Collision conclusions

- No candidate receives `DIRECT COLLISION` for its entire frozen theorem schema.
- CFP-1A's core explanation and quantitative random-projection mechanism are already mature; its remaining native/adaptive minimax stack has no credible matching path under the frozen broad class.
- CFP-1B remains unresolved after the bounded search, but unresolved status is not positive evidence. Its decisive finite-grid nonlinear lower implication is unsupported.
- CFP-1C's generic terms are standard or directly adjacent, while its only material term imports CFP-1B and adds another breakthrough.

Accordingly, the audit supports fatal-gate kills without asserting that a missing theorem is impossible or that any residual is novel.
