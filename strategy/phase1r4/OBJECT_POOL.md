# Phase 1R4A Native Object Pool

Six cards were admitted for screening: two per authorized cluster.  The number
is a search outcome, not a survival target.  Only R4-O01 passes Stage 0; no
closed card created a replacement right.

## R4-O01 — Iteration-level necessity of second-moment precision

1. **Object ID:** `R4-O01`.
2. **Cluster:** A — adaptive optimizer state dynamics.
3. **Verified ML problem/phenomenon:** AdamW stores a persistent second-moment
   buffer whose quantization can dominate training stability; current theory
   gives stricter sufficient precision for that buffer and local update-error
   mechanisms, but the iteration-level necessity of the precision scaling is
   unresolved at the screened object.
4. **Primary evidence:** Tang--Li--Zou Theorem 4.5 requires `q_V=O(T^-2)` in its
   displayed sufficient specialization; Gupta et al. Theorem 1 isolates an
   unbounded one-step AdamW distortion caused by the quantized denominator;
   4-bit-state implementations treat the same state as a real memory target.
5. **Why ICLR should care:** a converse would tell theory and systems work
   whether logarithmically increasing state precision is structural or an
   artifact of an upper-bound proof, directly affecting precision allocation.
6. **Learner/model native input:** an explicit finite dataset defining a
   constant-dimensional smooth finite-sum least-squares objective, AdamW
   hyperparameters, initialization, horizon and the specified state datatype.
7. **Native output/decision:** the optimizer trajectory and the horizon
   stationarity statistic
   `S_T=(T^-1 sum_{t=0}^{T-1} ||grad F(w_t)||_2^2)^(1/2)`.
8. **Exact information access:** exact rational objective/gradients,
   full-precision weights and first moment; round-to-nearest binary-mantissa
   storage only for the second moment after each update; no exponent clipping.
9. **Observable quantities:** all iterates, gradients, stored/dequantized
   second moments, rounding cells, update sizes and `S_T`.
10. **Explicitly unavailable quantities:** no stochastic-gradient oracle,
    hidden loss-quality label, adaptive precision oracle, master-weight
    rounding, underflow/overflow event, or post hoc change of quantizer.
11. **Smallest finite mathematical object:** a family of least-squares
    objectives with `d<=2`, at most four rational examples and the full
    `(w_t,m_t,v_t)` recursion under an `M`-mantissa floating format.
12. **Known positive result:** Tang--Li--Zou prove near-full-precision
    stationarity when all component errors, including `v_t`, decay at their
    prescribed rates; moderate-bit state quantizers work empirically.
13. **Known negative/counterexample:** Gupta et al. prove a one-step AdamW
    update discrepancy can be unbounded under linear state quantization; this
    does not yet imply long-horizon stationarity failure.
14. **Closest exact-object theorem:** Tang--Li--Zou Theorem 4.5 (persistent
    quantized Adam, sufficient rate) plus Gupta et al. Theorem 1 (state
    denominator, one-step lower distortion).  Neither has the same isolated
    access, quantifiers and terminal target.
15. **Proposed separating question:** for the frozen state-only quantizer, is
    `M=Omega(log T)` necessary to retain a vanishing full-precision-order
    `S_T` on some fixed-dimensional explicit finite-sum objective?
16. **Why the question is not an old ID:** it uses neither R2-G03's exposure /
    commutator language nor any G07/Round-3 object; the variable is an actual
    stored optimizer state with a specified implementation rule.
17. **Direct-collision status:** `QUALIFIED NONCOLLISION — DENSE COLLISION
    NEIGHBORHOOD`; see the seven-field comparison in
    `literature/round4/DIRECT_COLLISION_SCREEN.md`.
18. **Cheapest falsifier:** show that every apparent long-run obstruction is
    either only a one-step parameter discrepancy, only weight rounding, or is
    removed by a uniform rescaling/conjugacy of the exact same state recursion.
19. **Possible kernel signal:** an exact constant-dimensional construction
    whose rounding-cell itinerary certifies nonvanishing `S_T` for
    `M=o(log T)` while the identical full-precision recursion has vanishing
    `S_T`.
20. **Possible kernel failure:** no such separation in the frozen family; the
    only witnesses require underflow/overflow, changed access, a growing
    dimension/dataset, or reduce to the published one-step distortion.
21. **G7/G8/G9 soft flags:** `LIFT FROM FINITE OBJECT UNCERTAIN`; `NEGATIVE
    BRANCH UNCERTAIN`; `FULL PAPER FLOOR UNCERTAIN`; `DENSE COLLISION
    NEIGHBORHOOD`.  G7 is not currently a two-primary-route requirement because
    the proposed output is itself a fixed-dimensional optimization converse.
22. **Stage-0 disposition:** `OBJECT-VALID`.

## R4-O02 — Batch/order-dependent Adam margin geometry

1. **Object ID:** `R4-O02`.
2. **Cluster:** A — adaptive optimizer state dynamics.
3. **Verified ML problem/phenomenon:** full-batch and incremental Adam can
   converge to different normalized classifiers on the same separable data.
4. **Primary evidence:** Zhang--Zou--Cao prove full-batch Adam's `l_inf`
   max-margin direction; Baek--Song--Yun prove per-sample Adam can instead have
   data-dependent Mahalanobis geometry and realize `l2` examples.
5. **Why ICLR should care:** batching is implementation-native and changes
   generalization-relevant implicit bias even when the objective is unchanged.
6. **Learner/model native input:** a finite linearly separable labeled dataset,
   logistic/exponential loss, Adam parameters and a batching/order rule.
7. **Native output/decision:** the normalized limiting classifier and margin.
8. **Exact information access:** every labeled training example and the exact
   full-batch or cyclic single-example gradient used by Adam.
9. **Observable quantities:** data, order, moments, iterates, margins and the
   fixed-point covariance appearing in the incremental characterization.
10. **Explicitly unavailable quantities:** no population labels, test labels,
    unknown optimum oracle or counterfactual batch process.
11. **Smallest finite mathematical object:** a finite separable linear dataset
    with explicit cyclic Adam recursion.
12. **Known positive result:** full-batch Adam reaches maximum `l_inf` margin
    under the published conditions.
13. **Known negative/counterexample:** incremental Adam admits concrete
    datasets with `l2` rather than `l_inf` bias; Signum can remain invariant.
14. **Closest exact-object theorem:** Baek--Song--Yun, ICLR 2026, main
    incremental-Adam and Signum results.
15. **Proposed separating question:** can cyclic sample order change Adam's
    asymptotic margin geometry while the dataset and objective remain fixed?
16. **Why the question is not an old ID:** it is not R2-G03's affine order
    commutator; it asks for the optimizer's native limiting classifier.
17. **Direct-collision status:** exact collision in input, update access,
    target and finite datasets.
18. **Cheapest falsifier:** read the ICLR 2026 theorem and its explicit
    `l2`/`l_inf` constructions.
19. **Possible kernel signal:** none beyond an already published result.
20. **Possible kernel failure:** every decision-changing output is already
    supplied by the direct theorem.
21. **G7/G8/G9 soft flags:** none can override the direct-collision hard gate.
22. **Stage-0 disposition:** `CLOSE — DIRECT COLLISION`.

## R4-O03 — Negative curvature as a necessary oversquashing signature

1. **Object ID:** `R4-O03`.
2. **Cluster:** B — GNN oversquashing and structural bottlenecks.
3. **Verified ML problem/phenomenon:** curvature-based rewiring treats highly
   negative local curvature as an oversquashing signal, but the signal misses
   severe source--target attenuation.
4. **Primary evidence:** Chen et al. Theorem 4 gives finite GCN graph families
   with asymptotically severe Jacobian attenuation and positive values for
   multiple discrete curvatures.
5. **Why ICLR should care:** local graph diagnostics guide widely used rewiring
   schemes, so a failed necessity claim changes how they should be interpreted.
6. **Learner/model native input:** a finite graph, node features and a fixed
   multi-layer GCN/message-passing rule.
7. **Native output/decision:** source--target representation sensitivity and a
   decision whether an edge is flagged as an oversquashing bottleneck.
8. **Exact information access:** full graph adjacency/degrees, model weights
   and the chosen curvature definition.
9. **Observable quantities:** exact discrete curvature and the finite Jacobian.
10. **Explicitly unavailable quantities:** no test labels, hidden tasks or
    counterfactual graph oracle.
11. **Smallest finite mathematical object:** the explicit `G^c_{n,m}` family
    with source/target vertices and an L-layer GCN.
12. **Known positive result:** negative curvature supplies useful sufficient
    bounds/heuristics in earlier curvature analyses.
13. **Known negative/counterexample:** Theorem 4 shows high negative curvature
    is not necessary for severe oversquashing across eight definitions.
14. **Closest exact-object theorem:** Chen et al., ICLR 2026, Theorem 4.
15. **Proposed separating question:** is negative discrete curvature necessary
    for severe finite-graph source--target Jacobian attenuation?
16. **Why the question is not an old ID:** it is native to a new finite-graph
    cluster, but newness from project history cannot defeat literature identity.
17. **Direct-collision status:** same graph/model access, necessity target and
    explicit counterexample family.
18. **Cheapest falsifier:** instantiate Chen et al.'s `G^c_{n,m}` theorem.
19. **Possible kernel signal:** none not already certified.
20. **Possible kernel failure:** any new example would only duplicate the
    published necessity failure.
21. **G7/G8/G9 soft flags:** none relevant after the hard collision.
22. **Stage-0 disposition:** `CLOSE — DIRECT COLLISION`.

## R4-O04 — Effective resistance control of GNN sensitivity

1. **Object ID:** `R4-O04`.
2. **Cluster:** B — GNN oversquashing and structural bottlenecks.
3. **Verified ML problem/phenomenon:** pairwise and aggregate message-passing
   sensitivity depend on global graph connectivity not captured by distance
   alone.
4. **Primary evidence:** Black et al. bound a GNN Jacobian by normalized-walk
   powers and effective resistance; Di Giovanni et al. independently connect
   model width/depth and topology.
5. **Why ICLR should care:** a computable global connectivity object can
   explain and guide graph rewiring.
6. **Learner/model native input:** a finite non-bipartite graph and fixed
   message-passing architecture with derivative bounds.
7. **Native output/decision:** pairwise or total Jacobian sensitivity after a
   fixed number of layers.
8. **Exact information access:** adjacency/degrees/Laplacian, depth and model
   derivative bounds.
9. **Observable quantities:** effective resistance, spectrum, normalized-walk
   probabilities and Jacobians.
10. **Explicitly unavailable quantities:** no unknown labels or optimal rewired
    graph oracle.
11. **Smallest finite mathematical object:** a connected finite graph, its
    normalized Laplacian pseudoinverse and an r-layer MPNN.
12. **Known positive result:** Theorem 3.3 of Black et al. gives the pairwise
    resistance/Jacobian upper bound; Corollary 3.6 gives a global form.
13. **Known negative/counterexample:** resistance is not a necessary-and-
    sufficient task certificate and curvature proxies can fail, but that does
    not reopen the already-proved upper-bound question.
14. **Closest exact-object theorem:** Black et al., ICML 2023, Lemma 3.2,
    Theorem 3.3 and Corollary 3.6.
15. **Proposed separating question:** can effective resistance control native
    pairwise GNN Jacobian sensitivity on a finite graph?
16. **Why the question is not an old ID:** new cluster and object, but already
    present in external literature.
17. **Direct-collision status:** exact input/access/target/guarantee collision.
18. **Cheapest falsifier:** specialize Theorem 3.3 to the proposed graph/model.
19. **Possible kernel signal:** none beyond a theorem specialization.
20. **Possible kernel failure:** any finite certificate is a standard
    evaluation of the published bound.
21. **G7/G8/G9 soft flags:** none can override the direct collision.
22. **Stage-0 disposition:** `CLOSE — DIRECT COLLISION`.

## R4-O05 — Alias-free cross-resolution representation equivalence

1. **Object ID:** `R4-O05`.
2. **Cluster:** C — neural-operator discretization boundaries.
3. **Verified ML problem/phenomenon:** a discrete neural-operator map may fail
   to represent one common function-space operator across grids because
   sampling/reconstruction aliases frequencies introduced by the operator.
4. **Primary evidence:** Bartolucci et al. define operator aliasing and ReNO,
   and give a pointwise-squaring bandwidth witness; Gao et al. separately
   define cross-resolution mismatch errors.
5. **Why ICLR should care:** zero-shot super-resolution requires more than
   parameter-count independence from a grid.
6. **Learner/model native input:** sampled functions, specified analysis /
   synthesis frames and a discrete operator map.
7. **Native output/decision:** reconstructed output function and whether maps
   at two resolutions represent the same continuous operator.
8. **Exact information access:** sample/frame coefficients, reconstruction
   maps and discrete network operations.
9. **Observable quantities:** operator aliasing norm and representation-
   equivalence error.
10. **Explicitly unavailable quantities:** no continuum oracle beyond the
    declared operator class and reconstruction map.
11. **Smallest finite mathematical object:** bandlimited inputs, two sampling
    grids and the pointwise square operator/discrete map.
12. **Known positive result:** ReNO gives zero aliasing when the commuting
    representation conditions hold.
13. **Known negative/counterexample:** squaring expands bandwidth, so an
    unchanged output grid aliases; doubling resolution removes that witness.
14. **Closest exact-object theorem:** Bartolucci et al., Definitions
    3.1/3.3/3.4 and Example 3.2.
15. **Proposed separating question:** do two finite-grid implementations
    uniquely determine the same continuous operator exactly when their
    representation-equivalence error vanishes?
16. **Why the question is not an old ID:** it is a new native operator object,
    but is already the definition and construction of ReNO.
17. **Direct-collision status:** exact object, access, target and certificate
    collision.
18. **Cheapest falsifier:** compute the published commuting diagram and
    squaring example.
19. **Possible kernel signal:** none beyond the existing definition/example.
20. **Possible kernel failure:** a new finite-grid witness would be another
    direct application of sampling/frame theory.
21. **G7/G8/G9 soft flags:** none relevant after the hard collision.
22. **Stage-0 disposition:** `CLOSE — DIRECT COLLISION`.

## R4-O06 — Separating sample, grid and truncation errors

1. **Object ID:** `R4-O06`.
2. **Cluster:** C — neural-operator discretization boundaries.
3. **Verified ML problem/phenomenon:** learning an operator from finitely many
   gridded function pairs incurs statistical, discretization and spectral
   truncation errors that are absent or conflated in finite-dimensional
   regression.
4. **Primary evidence:** Subedi--Tewari analyze a DFT least-squares estimator
   for Fourier linear operators and establish nonasymptotic upper and lower
   contributions in sample count, grid size and cutoff.
5. **Why ICLR should care:** the tradeoff governs training resolution,
   zero-shot resolution transfer and data acquisition.
6. **Learner/model native input:** `n` sampled input/output function pairs on
   an `N^d` uniform grid and a Fourier cutoff `K`.
7. **Native output/decision:** a learned Fourier-linear operator and its
   full-resolution excess risk.
8. **Exact information access:** only grid values in the training sample and
   the DFT estimator/class parameters.
9. **Observable quantities:** `n`, `N`, `K`, empirical coefficients and risk
   under the stated data distribution.
10. **Explicitly unavailable quantities:** unobserved continuum Fourier
    coefficients and the true operator.
11. **Smallest finite mathematical object:** scalar Sobolev functions on a
    periodic torus, a finite DFT grid and a bounded Fourier-multiplier class.
12. **Known positive result:** an excess-risk upper bound separates
    statistical, discretization and truncation terms.
13. **Known negative/counterexample:** a matching-form lower bound shows that
    all three sources persist over the stated class.
14. **Closest exact-object theorem:** Subedi--Tewari, Theorems 1--2.
15. **Proposed separating question:** can statistical, grid-discretization and
    spectral-truncation errors be controlled separately for a learned Fourier
    linear operator from finite grid data?
16. **Why the question is not an old ID:** it is new to the project but already
    solved at the exact screened model externally.
17. **Direct-collision status:** exact input/access/target and upper/lower
    guarantee collision.
18. **Cheapest falsifier:** specialize the published estimator and bounds.
19. **Possible kernel signal:** none not already contained in Theorems 1--2.
20. **Possible kernel failure:** extending to a nonlinear/PDE object would
    change the frozen object and likely introduce the prohibited double bridge.
21. **G7/G8/G9 soft flags:** no soft flag can repair the hard collision.
22. **Stage-0 disposition:** `CLOSE — DIRECT COLLISION`.

## Stage-0 count

| Cluster | Cards | `OBJECT-VALID` | Closed |
|---|---:|---:|---:|
| A | 2 | 1 | 1 |
| B | 2 | 0 | 2 |
| C | 2 | 0 | 2 |
| **Total** | **6** | **1** | **5** |

