# Phase 1R5A Object Pool

**Authority:** intake only.  Six is the generation cap, not a survival quota.
Exactly two records were examined per authorized cluster; every record hit a
hard intake close.  No proof kernel or candidate specification was executed.

## R5-O01 — Exact deletion versus infinitesimal influence ordering

1. **Object ID:** `R5-O01`.
2. **Cluster:** A — exact and stagewise data attribution.
3. **Verified ML problem:** in ridge/linear regression, practitioners rank
   training samples by an influence approximation although exact case deletion
   can be computed and can change the ranking.
4. **Primary source anchors:** Allen 1974 PRESS; Koh--Liang 2017; Ren et al.
   Theorems 4.3/4.5--4.7; Lee et al. §§2.2--3.
5. **Native input:** rational design matrix `X`, response `y`, ridge parameter
   `lambda>0`, and one declared linear validation/prediction functional.
6. **Native target:** the sign and total ordering of the exact leave-one-out
   functional changes across training samples.
7. **Information/query access:** full finite training set and exact ridge solve;
   no external retraining oracle is needed.
8. **Observable quantities:** residuals, inverse regularized Gram matrix,
   leverages, validation covariances and local influence values.
9. **Unavailable quantities:** population risk, test labels outside the declared
   validation functional and any latent “true contribution.”
10. **Exact finite object:** the rational matrix inverse and `n` case-deletion
    scalars; exact algebraic signs suffice when the input is rational.
11. **Exact separating question:** do local influence and exact leave-one-out
    induce the same weak order, including ties, on all `n` samples?
12. **Closest theorem:** PRESS/Sherman--Morrison gives the exact deletion effect;
    the local influence is the numerator without the finite leverage correction
    (up to the declared target convention).
13. **Direct-collision comparison:** no paper was found stating this exact
    order-equivalence sentence, but all quantities and the deletion formula are
    classical; the residue is not a research gap.
14. **Positive kernel certificate:** every pairwise exact sign comparison for
    the two score vectors agrees, with exact zero handling.
15. **Negative kernel certificate:** one rational pair whose two score
    differences have opposite signs or one has a tie and the other does not.
16. **Why both certificates are bounded:** there are `n(n-1)/2` rational sign
    comparisons; this is Type T2.
17. **Finite-decision reduction:** compute both closed-form vectors and compare
    their pairwise weak-order matrices exactly.
18. **Inconclusive risk:** `LOW`; arithmetic decides it, but decisiveness does
    not create scientific novelty.
19. **G7/G8/G9 flags:** G7 clear; G8 symmetric; `FULL PAPER FLOOR UNCERTAIN` is
    fatal here because the entire result is a direct formula evaluation.
20. **Historical non-reopening audit:** it does not reuse the R2 unlearning
    quotient or R4 separatrix object; history is clean but does not cure the
    standard-mathematics failure.
21. **Stage-0 disposition:** `CLOSE — STANDARD MATHEMATICS`.

## R5-O02 — Order invariance of exact finite-trajectory attribution

1. **Object ID:** `R5-O02`.
2. **Cluster:** A — exact and stagewise data attribution.
3. **Verified ML problem:** exact replay/leave-one-out contribution in finite
   linear or quadratic SGD depends on when a sample occurs because later update
   Jacobians transport its perturbation.
4. **Primary source anchors:** Lee et al. stagewise framing; Shi et al.
   counterfactual/accumulative SGD definitions and error results; Deng et al.
   trajectory error decomposition.
5. **Native input:** finite affine sample-update maps, step sizes, initialization,
   ordered training schedule, removed sample and linear validation target.
6. **Native target:** exact equality or change of the sample's final attribution
   under specified adjacent order swaps/stage moves.
7. **Information/query access:** all samples, update maps and the exact finite
   trajectory; no population or retraining oracle.
8. **Observable quantities:** update matrices, forcing vectors, prefix/suffix
   products, reachable states and exact replay difference.
9. **Unavailable quantities:** latent semantic training stages and any true
   causal contribution outside the declared counterfactual.
10. **Exact finite object:** products of rational affine maps over a fixed
    horizon and their adjacent-swap differences.
11. **Exact separating question:** is attribution invariant to every declared
    adjacent swap exactly when the corresponding affine commutator annihilates
    the reachable state/forcing subspace?
12. **Closest theorem:** trajectory-influence work already propagates finite
    perturbations/approximations; the exact separator is an affine-map
    commutator calculation.
13. **Direct-collision comparison:** no external theorem with every exact field
    was needed because the same native order/commutator object was already
    rejected internally as R2-G03.
14. **Positive kernel certificate:** all finitely many adjacent-swap difference
    vectors vanish on the frozen reachable vectors.
15. **Negative kernel certificate:** one exact adjacent swap with a nonzero
    validation projection.
16. **Why both certificates are bounded:** a finite sequence has finitely many
    swaps and exact matrix products; Type T2.
17. **Finite-decision reduction:** adjacent transpositions generate all
    permutations, so exact swap identities decide the frozen invariance claim.
18. **Inconclusive risk:** `LOW` for the finite identity, but the research object
    is historically unavailable.
19. **G7/G8/G9 flags:** no soft flag can override historical reopening; the
    external trajectory literature also leaves a dense collision neighborhood.
20. **Historical non-reopening audit:** fatal—the proposed certificate is the
    affine exposure/order commutator at the core of R2-G03, with “attribution”
    replacing the earlier label.
21. **Stage-0 disposition:** `CLOSE — HISTORICAL REOPENING`.

## R5-O03 — Top-p support identifiability from interval probabilities

1. **Object ID:** `R5-O03`.
2. **Cluster:** B — truncated language-model support and finite automata.
3. **Verified ML problem:** finite-precision or approximate probability access
   can change the token set retained by nucleus/top-`p` decoding near an
   ordering or cumulative-probability boundary.
4. **Primary source anchors:** Bhattamishra et al. truncated-support motivation;
   Weiss et al. conditional-probability observations; Ye et al. noisy-query
   robustness; weighted-automata extraction literature.
5. **Native input:** known finite PDFA states, finite alphabet, deterministic
   tie rule, threshold `p`, and rational interval bounds for every next-token
   probability at every state.
6. **Native target:** whether the exact top-`p` retained token set is identical
   for every probability vector in each interval-simplex cell.
7. **Information/query access:** the state-indexed probability intervals and
   automaton transitions; no exact hidden probabilities.
8. **Observable quantities:** interval endpoints, simplex constraints, token
   order feasibility and cumulative-mass extrema.
9. **Unavailable quantities:** the true point inside each interval box and any
   neural LM state not represented by the declared PDFA.
10. **Exact finite object:** finitely many rational polytopes indexed by token
    orderings and threshold-crossing positions.
11. **Exact separating question:** is one deterministic truncated support set
    forced over every feasible probability vector, or do two feasible vectors
    produce different sets?
12. **Closest theorem:** no exact top-`p` paper-level theorem was found; robust
    automata learning treats different noise/target models.
13. **Direct-collision comparison:** qualified noncollision only; it gives no
    positive credit.
14. **Positive kernel certificate:** for each state, exact LP/order-cell bounds
    prove one ordering prefix is selected throughout the feasible polytope.
15. **Negative kernel certificate:** two rational feasible probability vectors
    in the same observation box with different retained supports.
16. **Why both certificates are bounded:** alphabet and states are finite; each
    ordering cell is a rational polytope; Type T1/T2.
17. **Finite-decision reduction:** enumerate the finitely many token orderings
    or solve equivalent rational LP feasibility problems, with a completeness
    proof from the order-cell partition.
18. **Inconclusive risk:** `LOW` under known-state access; under black-box prefix
    access it becomes `HIGH` because state/representation identification is a
    separate bridge.
19. **G7/G8/G9 flags:** G7 is fatal under black-box access; under known states
    G7 clears but G9 fails because the theorem is robust sorting/LP.
20. **Historical non-reopening audit:** not R2 parallel decoding and not R4;
    history is clean.
21. **Stage-0 disposition:** `CLOSE — STANDARD MATHEMATICS`.

## R5-O04 — Whether NSP labels remove DFA learning hardness

1. **Object ID:** `R5-O04`.
2. **Cluster:** B — truncated language-model support and finite automata.
3. **Verified ML problem:** next-symbol prediction supplies prefix acceptance
   and viable-next-symbol labels beyond ordinary positive examples, raising the
   question whether these labels make regular support efficiently learnable.
4. **Primary source anchors:** Bhattamishra--Blunsom--Kanade; Angluin `L*`;
   Kearns--Valiant; Weiss et al.; Daviaud--Johnson.
5. **Native input:** positive strings from a fixed-length acyclic DFA together
   with the exact NSP labels defined by Bhattamishra et al.
6. **Native target:** polynomial-time weak/PAC learning of the DFA language.
7. **Information/query access:** positive-example NSP only; membership and
   equivalence queries are not silently added.
8. **Observable quantities:** sampled accepted strings, prefix membership and
   viable next symbols.
9. **Unavailable quantities:** arbitrary membership queries, equivalence
   counterexamples, target automaton and negative samples.
10. **Exact finite object:** the padded acyclic DFA `A^oplus` of Lemma 3.3.
11. **Exact separating question:** do the richer NSP labels eliminate the known
    efficient-learning obstruction for polynomial-state fixed-length ADFAs?
12. **Closest theorem:** Bhattamishra et al. Theorem 3.4 and Corollary 3.4.1.
13. **Direct-collision comparison:** exact input, access, quantifiers, target,
    finite reduction and cryptographic hardness consequence coincide.
14. **Positive kernel certificate:** an efficient NSP learner would compose
    with the padded construction to learn the conventional class.
15. **Negative kernel certificate:** under Kearns--Valiant cryptographic
    assumptions, no polynomial-time weak NSP learner exists.
16. **Why both certificates are bounded:** the finite padding reduction and
    theorem specialization are explicit; Type T4.
17. **Finite-decision reduction:** Lemma 3.3 proves all early NSP labels fixed
    and the terminal label encodes the original classification.
18. **Inconclusive risk:** `LOW`; the object is already decided.
19. **G7/G8/G9 flags:** none can override exact collision.
20. **Historical non-reopening audit:** distinct from Round-2 parallel masked
    decoding; external collision, not project history, is fatal.
21. **Stage-0 disposition:** `CLOSE — DIRECT COLLISION`.

## R5-O05 — Descent-direction boundary for truncated hypergradients

1. **Object ID:** `R5-O05`.
2. **Cluster:** C — bilevel and truncated-hypergradient boundaries.
3. **Verified ML problem:** differentiating through only the last `K` lower
   optimization steps can produce a biased hypergradient whose direction may
   or may not descend the exact hyperobjective.
4. **Primary source anchors:** Shaban et al. Proposition 3.1, Lemma 3.2 and
   Theorems 3.3--3.5; Grazzi et al.; Giovannelli et al.; Ji--Liang.
5. **Native input:** finite rational quadratic upper/lower objectives, inner GD
   step size, initialization, total inner steps `T` and truncation depth `K`.
6. **Native target:** whether the truncated vector is a strict descent direction
   for the exact finite-horizon or implicit hypergradient, as declared.
7. **Information/query access:** all matrices/vectors and exact finite
   derivatives; no free lower-optimum or inverse-Hessian oracle beyond what the
   finite quadratic permits computing.
8. **Observable quantities:** inner transition matrix, cross-Hessian, exact and
   truncated matrix polynomials and their inner product.
9. **Unavailable quantities:** unknown lower solution in a general nonlinear
   problem and any undeclared planning/second-order oracle.
10. **Exact finite object:** rational matrix powers and the scalar
    `h_K^T grad Phi`.
11. **Exact separating question:** is `h_K^T grad Phi>0`, `=0` or `<0` on the
    given finite quadratic instance?
12. **Closest theorem:** Shaban Lemma 3.2 gives sufficient descent conditions;
    Theorem 3.5 gives a failure instance; Proposition 3.6 identifies the
    Neumann limit; Grazzi gives iteration-complexity comparisons.
13. **Direct-collision comparison:** the exact fixed-instance trichotomy is not
    a named published theorem, but it is literally evaluation of one known
    matrix polynomial sign.
14. **Positive kernel certificate:** exact positivity of the rational/algebraic
    inner product.
15. **Negative kernel certificate:** exact nonpositivity, with an explicit
    vector witness for disagreement if desired.
16. **Why both certificates are bounded:** finite matrix arithmetic decides the
    sign; Type T2.
17. **Finite-decision reduction:** unroll the declared `T` lower steps,
    differentiate the final `K`, compute the exact comparator and test one
    scalar sign.
18. **Inconclusive risk:** `LOW`; the scientific-content risk, not decision
    risk, is fatal.
19. **G7/G8/G9 flags:** G7 clear, G8 clear, G9 fatal—the result is a single
    standard matrix sign inside a heavily occupied theory neighborhood.
20. **Historical non-reopening audit:** no R4/R2 identity, but merely changing
    matrices or `K` cannot create a new theory program.
21. **Stage-0 disposition:** `CLOSE — STANDARD MATHEMATICS`.

## R5-O06 — Differentiability boundary under lower-level uniform convexity

1. **Object ID:** `R5-O06`.
2. **Cluster:** C — bilevel and truncated-hypergradient boundaries.
3. **Verified ML problem:** for `p>2` uniform convexity the ordinary lower
   Hessian can be singular, so existence and smoothness of the hypergradient
   depend on the upper/lower vanishing order at the degenerate solution.
4. **Primary source anchors:** Wu et al. Theorem 4.1 and Lemmas B.2/B.4/B.6;
   Chen--Xu--Zhang general-convex hardness.
5. **Native input:** explicit finite polynomial `f(x,y),g(x,y)`, uniform-
   convexity exponent `p`, coefficient bounds and the declared lower solution.
6. **Native target:** differentiability of the composed hyperobjective and
   existence of the generalized implicit hypergradient at a degenerate point.
7. **Information/query access:** exact polynomial coefficients and derivatives;
   no unknown optimum oracle beyond the explicitly supplied finite solution.
8. **Observable quantities:** the coordinate power map, derivative vanishing
   order and generalized Hessian.
9. **Unavailable quantities:** stochastic population objectives and latent
   branches of a nonunique lower solution.
10. **Exact finite object:** finite polynomial coefficients and the local
    vanishing-order test after `z=sign(y)|y|^(p-1)`.
11. **Exact separating question:** does differentiability hold exactly when
    `||grad h(y)||/||y||^(p-2) -> 0` at the lower optimum?
12. **Closest theorem:** Wu et al. Lemma B.6 states this iff; Theorem 4.1 gives
    the resulting hypergradient and Hölder properties.
13. **Direct-collision comparison:** exact condition, quantifiers, local target
    and consequence coincide.
14. **Positive kernel certificate:** verify Lemma B.6's vanishing-order
    condition and Theorem 4.1 assumptions.
15. **Negative kernel certificate:** exhibit a path with nonvanishing ratio,
    which violates differentiability under the same lemma.
16. **Why both certificates are bounded:** finite polynomial order and existing
    theorem specialization; Type T4.
17. **Finite-decision reduction:** polynomial leading terms decide the ratio;
    no new kernel is required.
18. **Inconclusive risk:** `LOW`; already decided.
19. **G7/G8/G9 flags:** none can override direct collision.
20. **Historical non-reopening audit:** historically new to the project, but
    external identity closes it.
21. **Stage-0 disposition:** `CLOSE — DIRECT COLLISION`.

## Stage-0 totals

| Cluster | Cards | `OBJECT-VALID` | Standard mathematics | Direct collision | Historical reopening |
|---|---:|---:|---:|---:|---:|
| A | 2 | 0 | 1 | 0 | 1 |
| B | 2 | 0 | 1 | 1 | 0 |
| C | 2 | 0 | 1 | 1 | 0 |
| **Total** | **6** | **0** | **3** | **2** | **1** |

No closure creates a replacement right.  No candidate directory is justified.
