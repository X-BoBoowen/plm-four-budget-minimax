# Phase 1R3 Theorem-Seam Ledger

**Status:** five source-pair candidates were fully recorded; **zero is admitted
as a theorem seam**.  An `R3-Sxx` identifier denotes an audited candidate
record, not a survivor.  Every record below fails at least one conjunctive gate
and is closed without replacement.

## R3-S01 — Learned retrieval versus exogenous noisy-context theory

1. **Frontier:** Retrieval-augmented learning/RAG.
2. **Verified ML phenomenon:** `VERIFIED RESULT` — learned retrieval can improve
   prediction, while increasingly irrelevant or distant items can cause an
   improve-then-degrade risk curve.
3. **Why ICLR should care:** Retrieval depth is a deployed inference decision;
   a valid observable stopping boundary would connect retrieval training and
   context selection.
4. **Native problem input:** i.i.d. query/label samples, a datastore, retriever
   and predictor classes, and retrieved scores/items.
5. **Learner/algorithm access:** training samples and retriever/predictor
   evaluations; no relevance labels, latent noise exponent or target regression
   vector unless explicitly supplied.
6. **Observable primitives:** retrieved ranks/scores, item embeddings,
   predictions, training losses and sample sizes.
7. **Theorem Anchor A — complete citation and locus:** Basu, Rawat and Zaheer,
   *A Statistical Framework for Data-dependent Retrieval-Augmented Models*,
   ICML 2024, Theorems 3.3--3.4, pp. 6--7.
8. **Theorem Anchor B or exact missing cell:** Guo, Tao, Ming, Nowak and Liang,
   *Retrieval-Augmented Generation as Noisy In-Context Learning*,
   arXiv:2506.03100, Theorem 1, Proposition 2 and Theorems 2--3.  Attempted cell:
   for a learned retriever, infer from native scores a stopping rule attaining
   the oracle risk over all `k` without assuming the query-dependent Gaussian
   noise law.
9. **Field-by-field quantifier comparison:** A ranges over learned softmax
   retrievers/predictors and i.i.d. classification data, bounding excess risk;
   B fixes a one-layer linear-attention predictor and a Gaussian linear-
   regression task with stipulated ordered noise, giving population risk.  The
   input, hypothesis quantifier, task distribution and guarantee differ.
10. **Exact unresolved distinction:** Whether score/rank observables identify
    enough of B's distance-dependent noise law to transfer its optimal-count
    boundary to A's learned-retrieval input model.
11. **Seam type:** attempted prediction-conflict/characterization gap.
12. **Source-stated / inferred / mixed:** `OUR INFERENCE` from verified anchors.
13. **Smallest finite decisive object:** two finite datastores with identical
    score/rank arrays and labels on the training queries but different
    conditional relevance/noise on a held-out query.
14. **Immediate-death counterexample:** the paired datastores above yield the
    same native input yet opposite optimal retrieval counts; any score-only
    boundary is nonidentified.
15. **Success branch:** an observable sufficient statistic plus adaptive
    retrieval rule and excess-risk upper/lower bounds.
16. **Negation/impossibility branch:** same-observable paired retrieval worlds
    with separated oracle-optimal counts and unavoidable regret.
17. **Why either branch could change ML understanding:** it would separate when
    retrieval depth is learnable from logged data from when extra relevance
    supervision is information-theoretically required.
18. **Single- versus double-breakthrough audit:** fails; identifying the noise
    law/controlling statistic and proving the adaptive decision guarantee are
    independent bridges.
19. **Native computational interface audit:** a score-only rule is computable,
    but the theorem parameter in Anchor B is not native; adding relevance or a
    generative oracle changes the input model.
20. **Candidate proof-kernel family:** Le Cam paired-world construction plus
    model-selection lower bounds; no proof was started.
21. **Closest theorem-level collisions:** Basu et al. 2023 local-learning
    bounds; Bangachev et al. 2026 matching retrieval-dimension bounds.
22. **Cross-community synonym search:** nearest-neighbor/local learning;
    sign-rank and margin complexity; noisy in-context regression.
23. **Full-paper floor:** would require characterization plus both an adaptive
    upper bound and indistinguishability lower bound; the current record does
    not reach that floor with one breakthrough.
24. **Most dangerous Reviewer 2 objection:** the record equates a learned
    retrieval distribution with a stipulated Gaussian noise process that its
    native observations do not identify.
25. **Evidence confidence:** high on the anchor mismatch and source identities;
    medium on global collision coverage.
26. **Gate-by-gate result:** G1 PASS; G2 PASS; G3 **FAIL**; G4 **FAIL**; G5 PASS
    conditional on a score-only rule; G6 PASS; G7 **FAIL**; G8 PASS; G9 PASS
    only for the unrealized two-bridge result; G10 PASS provisionally.
27. **Preliminary disposition:** `CLOSED — QUANTIFIER/OBSERVABILITY/DOUBLE-BRIDGE`.

## R3-S02 — Observable boundary for weak-to-strong improvement

1. **Frontier:** Weak-to-strong learning, distillation and teacher--student
   mismatch.
2. **Verified ML phenomenon:** `VERIFIED RESULT` — strong students trained on
   weak labels can outperform the weak supervisor, but gains vary by task and
   remain below strong-label training.
3. **Why ICLR should care:** a pre-training-checkable boundary would determine
   when weak supervision is a learning resource rather than label noise.
4. **Native problem input:** weak-labeled examples, weak and strong model
   encodings, unlabeled target inputs, and a declared training rule.
5. **Learner/algorithm access:** no gold labels or target error; model features
   only if exposed by the input specification.
6. **Observable primitives:** weak predictions/confidence, unlabeled feature
   activations, training trajectory and agreement statistics.
7. **Theorem Anchor A — complete citation and locus:** Lang, Sontag and
   Vijayaraghavan, *Theoretical Analysis of Weak-to-Strong Generalization*,
   NeurIPS 2024, expansion definitions and Theorems 4.1--4.3.
8. **Theorem Anchor B or exact missing cell:** Medvedev et al., *Weak-to-Strong
   Generalization Even in Random Feature Networks, Provably*, ICML 2025,
   Theorems 3.1--3.3 and Section 4; current neighbor Geng, Hansen and Li,
   arXiv:2605.05742, Theorem 1.1/A.8.  Attempted cell: a gold-label-free
   statistic that is necessary/sufficient for strict student improvement across
   these regimes.
9. **Field-by-field quantifier comparison:** Anchor A treats robust-set
   expansion for classification and pseudolabel correction; Anchor B treats
   population random-feature regression with early stopping; the 2026 result
   treats finite-step linear logistic dynamics under ellipticity/angular
   conditions.  Loss, hypothesis class, training dynamics and guarantee differ.
10. **Exact unresolved distinction:** Whether one native, gold-label-free
    condition distinguishes improvement from non-improvement without assuming
    the theorem-specific latent expansion, spectrum or angular alignment.
11. **Seam type:** attempted characterization gap.
12. **Source-stated / inferred / mixed:** `MIXED` — source mechanisms are
    verified; their common observable boundary is inferred.
13. **Smallest finite decisive object:** finite binary classification tables
    with matched weak predictions/unlabeled feature Gram matrices but different
    gold labelings and opposite strong-student improvement.
14. **Immediate-death counterexample:** two target labelings preserve all
    permitted observables while reversing which early-stopped student beats the
    teacher.
15. **Success branch:** a native statistic with necessity/sufficiency and a
    training rule achieving a quantitative gain.
16. **Negation/impossibility branch:** indistinguishable weak-supervision
    instances with separated attainable improvement.
17. **Why either branch could change ML understanding:** it would establish
    whether improvement is predictable before paying for strong labels.
18. **Single- versus double-breakthrough audit:** fails; unifying the theorem
    objects requires a representation theorem, and transferring it to trained
    nonlinear models requires an additional learning-dynamics theorem.
19. **Native computational interface audit:** the obvious expansion/alignment
    quantities use gold labels, population targets or privileged features; they
    are not native to weak-only supervision.
20. **Candidate proof-kernel family:** paired-labeling indistinguishability and
    kernel-gradient-flow analysis; no complete argument was attempted.
21. **Closest theorem-level collisions:** Medvedev et al. already contain a
    positive/negative boundary in their model; Geng et al. occupy the linear
    dynamics regime.
22. **Cross-community synonym search:** pseudolabel correction, self-training,
    boosting, co-training expansion, random-feature spectral learning.
23. **Full-paper floor:** observable characterization plus constructive
    improvement and an impossibility boundary; unavailable with one bridge.
24. **Most dangerous Reviewer 2 objection:** any successful statistic either
    smuggles in gold error or is a representation-dependent proxy with no
    connection to the target theorem.
25. **Evidence confidence:** high on G3/G4/G7 failure; medium on forward-search
    saturation.
26. **Gate-by-gate result:** G1 PASS; G2 PASS; G3 **FAIL**; G4 **FAIL**; G5
    uncertain; G6 PASS; G7 **FAIL**; G8 PASS; G9 PASS only at the two-bridge
    target; G10 **FAIL** within the random-feature and linear submodels.
27. **Preliminary disposition:** `CLOSED — INCOMPARABLE REGIMES/LATENT CONDITION/COLLISION`.

## R3-S03 — Same-access public, robust and unforgeable watermarking boundary

1. **Frontier:** Watermarking, provenance and generated-content detection.
2. **Verified ML phenomenon:** `VERIFIED RESULT` — watermark detectability
   degrades under editing and paraphrase; cryptographic constructions obtain
   strong properties under entropy/key assumptions, while oracle-enabled
   attackers can erase broad schemes.
3. **Why ICLR should care:** public provenance is useful only if verification,
   robustness and unforgeability coexist under a deployable access model.
4. **Native problem input:** generator interface, emitted string/image,
   watermark public parameters and detector; optional secret generation key is
   explicit.
5. **Learner/algorithm access:** answer text/content and public detector; no
   semantic-quality or perturbation oracle unless explicitly granted.
6. **Observable primitives:** symbols, edit distance, public verification
   result, length/entropy bounds when certified by the generator.
7. **Theorem Anchor A — complete citation and locus:** Christ, Gunn and Zamir,
   *Undetectable Watermarks for Language Models*, COLT 2024, Definitions 5--9
   and Theorems 11--12; Golowich and Moitra, NeurIPS 2024, Definitions 2.4/2.6
   and Theorems 4.1, 5.1, 5.2.
8. **Theorem Anchor B or exact missing cell:** Zhang et al., *Watermarks in the
   Sand*, ICML 2024, Section 4.1 and Theorem 2/full Theorem 6.  Attempted cell:
   public detection and unforgeability with constant-fraction edit robustness
   against polynomial adversaries using exactly the answer/public-key input,
   without quality or perturbation oracles.
9. **Field-by-field quantifier comparison:** positive cryptographic results use
   keyed generation, entropy and pseudorandomness assumptions with symbolic edit
   channels; the impossibility quantifies over schemes admitting efficient
   quality-preserving mixing oracles.  Public image provenance and secret-key
   language detection add further modality/key differences.
10. **Exact unresolved distinction:** whether public verification changes the
    sharp edit-tolerance boundary in the same entropy, alphabet, adversary and
    access model.
11. **Seam type:** attempted statistical--computational and possibility--
    impossibility boundary.
12. **Source-stated / inferred / mixed:** `MIXED`.
13. **Smallest finite decisive object:** a finite alphabet, length `n`, explicit
    encoder/detector, bounded edit channel and enumerated polynomial-size
    adversary circuit for small `n`.
14. **Immediate-death counterexample:** a public detector whose accepting set
    enables forging or removal at the claimed edit budget under the same quality
    definition.
15. **Success branch:** construction plus security reduction and matching
    coding limit under one public interface.
16. **Negation/impossibility branch:** same-access efficient removal/forgery
    theorem or unconditional coding bound.
17. **Why either branch could change ML understanding:** it would tell deployers
    whether public verification inherently sacrifices robustness or only needs
    better codes/cryptography.
18. **Single- versus double-breakthrough audit:** fails; a coding-theoretic
    robustness result and a cryptographic public-unforgeability reduction are
    independent obligations.
19. **Native computational interface audit:** symbolic edit distance is native;
    semantic quality is not.  Granting a quality oracle changes the threat
    model, while public verification changes the key model.
20. **Candidate proof-kernel family:** pseudorandom/error-correcting codes and
    oracle-separation attacks; no construction or reduction was begun.
21. **Closest theorem-level collisions:** edit-distance pseudorandom codes;
    adaptive-user tracing; arXiv:2509.10577 coding limits; 2026 robust-signature
    constructions.
22. **Cross-community synonym search:** robust signatures, pseudorandom codes,
    steganography, traitor tracing, authentication and tamper detection.
23. **Full-paper floor:** efficient construction plus matching computational or
    coding boundary; not reachable by the present two-bridge program.
24. **Most dangerous Reviewer 2 objection:** with symbolic edits the coding
    literature already owns the boundary; with semantic edits the record relies
    on an unverifiable quality oracle.
25. **Evidence confidence:** high on direct-neighbor density and interface
    mismatch; medium on the newest preprint landscape.
26. **Gate-by-gate result:** G1 PASS; G2 PASS; G3 **FAIL** across current
    anchors; G4 **FAIL** for semantic robustness; G5 PASS only for symbolic
    channels; G6 PASS; G7 **FAIL**; G8 PASS; G9 PASS at the two-bridge target;
    G10 **FAIL**.
27. **Preliminary disposition:** `CLOSED — ACCESS MISMATCH/DOUBLE-BRIDGE/DIRECT COLLISION`.

## R3-S04 — Dynamic performative regret under partially endogenous data

1. **Frontier:** Performative prediction and endogenous data.
2. **Verified ML phenomenon:** `VERIFIED RESULT` — deployed decisions change
   future data; retraining convergence depends sharply on distribution-map
   sensitivity and history.
3. **Why ICLR should care:** real deployment data mix endogenous response with
   external drift, so a dynamic guarantee would govern retraining policies.
4. **Native problem input:** sequential deployed predictors and observed samples
   from their induced distributions.
5. **Learner/algorithm access:** samples and losses after deployment; no
   decomposition label distinguishing endogenous from exogenous mass and no
   oracle stable point.
6. **Observable primitives:** predictor sequence, sample batches, empirical
   risks and timestamps.
7. **Theorem Anchor A — complete citation and locus:** Perdomo et al.,
   *Performative Prediction*, ICML 2020, Theorem 3.5, Proposition 3.6 and
   Theorem 4.3; Khorsandi et al., NeurIPS 2025, Theorems 1, 3 and 6.
8. **Theorem Anchor B or exact missing cell:** Lee and Zrnic, *Partially
   Performative Prediction*, arXiv:2606.07890, Section 2 and Theorems 3.2/4.1.
   Attempted cell: minimax dynamic regret when `D_t(theta)=(1-alpha_t)D(theta)
   +alpha_t P_t`, with only samples from `D_t(theta_t)` and unknown
   `alpha_t,D,P_t`.
9. **Field-by-field quantifier comparison:** static anchors use a fixed
   sensitive distribution map and optimize convergence to stable points;
   Anchor B allows time-varying exogenous components and path-length comparators.
   The comparator and decomposition are not observed from the deployed mixture.
10. **Exact unresolved distinction:** whether sublinear dynamic regret is
    possible without observing or identifying the endogenous/exogenous
    decomposition, as a function only of observable distribution drift.
11. **Seam type:** attempted possibility--impossibility boundary.
12. **Source-stated / inferred / mixed:** `MIXED`; lower-bound need is
    source-stated, learner-native identifiability concern is inferred.
13. **Smallest finite decisive object:** two actions, two outcomes and two
    decompositions producing the same deployed sample law along the learner's
    path but different stable-point paths.
14. **Immediate-death counterexample:** observationally identical decompositions
    with linearly separated dynamic comparators.
15. **Success branch:** observable-drift algorithm with matching dynamic-regret
    upper bound.
16. **Negation/impossibility branch:** paired-decomposition lower bound showing
    linear regret unless an intervention or decomposition oracle is granted.
17. **Why either branch could change ML understanding:** it would separate
    ordinary distribution tracking from feedback-aware prediction in evolving
    deployments.
18. **Single- versus double-breakthrough audit:** fails; identifying a usable
    variation measure and proving the dynamic regret boundary are independent.
19. **Native computational interface audit:** empirical drift is computable;
    stable-point path length and mixture components are not.  Treating them as
    inputs silently strengthens access.
20. **Candidate proof-kernel family:** two-environment sequential
    indistinguishability plus dynamic-regret lower bounds; no proof was begun.
21. **Closest theorem-level collisions:** Khorsandi et al. matching static/
    affine-history rates; Cutler et al. local asymptotic minimax theory; Lee--
    Zrnic current dynamic upper bounds.
22. **Cross-community synonym search:** decision-dependent stochastic
    approximation, endogenous covariate shift, online learning with drifting
    comparators and variational inequalities.
23. **Full-paper floor:** algorithm plus same-access minimax lower bound and an
    observable variation characterization; presently needs two bridges.
24. **Most dangerous Reviewer 2 objection:** the proposed regret is measured
    against an oracle decomposition/stable path that the learner cannot infer.
25. **Evidence confidence:** high on static collisions and observability
    failure; medium on complete 2026 preprint saturation.
26. **Gate-by-gate result:** G1 PASS; G2 PASS; G3 PASS after fixing the mixture
    model; G4 **FAIL**; G5 PASS for sample-only algorithms; G6 PASS; G7 **FAIL**;
    G8 PASS; G9 PASS at the two-bridge target; G10 **FAIL** for the static/history
    subproblem.
27. **Preliminary disposition:** `CLOSED — NONNATIVE COMPARATOR/DOUBLE-BRIDGE`.

## R3-S05 — Memory decay as a boundary for last-iterate self-play

1. **Frontier:** Multi-agent learning and self-play dynamics.
2. **Verified ML phenomenon:** `VERIFIED RESULT` — average iterates can converge
   while actual last iterates cycle or converge arbitrarily slowly; algorithmic
   memory and feedback materially change the outcome.
3. **Why ICLR should care:** deployed self-play uses the current policy, so a
   code-checkable last-iterate boundary would connect training dynamics to the
   policy actually served.
4. **Native problem input:** a finite zero-sum matrix/polymatrix game, feedback
   protocol and explicit uncoupled update rule.
5. **Learner/algorithm access:** each player's own gradient or bandit feedback
   as declared; no opponent model or equilibrium oracle.
6. **Observable primitives:** payoff feedback, action iterates, declared update
   state and finite game encoding.
7. **Theorem Anchor A — complete citation and locus:** Cai et al., *Fast Last-
   Iterate Convergence of Learning in Games Requires Forgetful Algorithms*,
   NeurIPS 2024, Theorems 1--2, pp. 6--8.
8. **Theorem Anchor B or exact missing cell:** Cai, Luo, Wei and Zheng, *From
   Average-Iterate to Last-Iterate Convergence in Games*, NeurIPS 2025,
   Algorithm 1 and Theorems 2--4.  Attempted cell: a necessary-and-sufficient,
   update-code-checkable memory-decay condition for a dimension/game-norm-only
   last-iterate rate under gradient feedback.
9. **Field-by-field quantifier comparison:** Anchor A lower-bounds broad OFTRL
   instances on two-player 2-by-2 games; Anchor B transforms arbitrary average-
   convergent dynamics by playing running averages and reconstructing feedback
   under linear utilities.  The game class overlaps, but algorithm classes and
   the semantic meaning of the last iterate differ.
10. **Exact unresolved distinction:** whether any nontrivial code-level decay
    property exactly separates slow-memory dynamics from uncoupled dynamics
    admitting game-independent last-iterate rates.
11. **Seam type:** attempted characterization/possibility--impossibility
    boundary.
12. **Source-stated / inferred / mixed:** `OUR INFERENCE`.
13. **Smallest finite decisive object:** rational 2-by-2 zero-sum games and
    finite-memory or declared linear-kernel update rules.
14. **Immediate-death counterexample:** two update rules with the same proposed
    decay statistic but separated last-iterate behavior on one rational game.
15. **Success branch:** necessary/sufficient memory condition, rate theorem and
    constructive uncoupled algorithm.
16. **Negation/impossibility branch:** no scalar/local memory statistic can
    characterize the property; explicit paired algorithms or undecidability/
    oracle barrier.
17. **Why either branch could change ML understanding:** it would say whether
    “forgetfulness” is a real controlling quantity or merely a proof-specific
    description of OFTRL.
18. **Single- versus double-breakthrough audit:** fails in the present form;
    defining a representation-invariant code property and proving both rate and
    lower boundary are independent obligations.
19. **Native computational interface audit:** finite update code is native, but
    a universal semantic property of that code is not automatically decidable;
    restricting to linear kernels risks collapsing to existing OFTRL theory.
20. **Candidate proof-kernel family:** hard 2-by-2 games, transfer functions for
    linear-memory dynamics, and variational-inequality stability; no proof was
    started.
21. **Closest theorem-level collisions:** the two anchors themselves; Fiegel et
    al. 2026 matching bandit rates; Lotidis et al. 2025 noisy recurrence.
22. **Cross-community synonym search:** fading-memory systems, stability of
    dynamical systems, online algorithms with memory, VIs and ergodic-to-point
    convergence.
23. **Full-paper floor:** characterization plus constructive rate plus separating
    lower bound; the current object cannot reach it with one bridge.
24. **Most dangerous Reviewer 2 objection:** A2L calls a running average the new
    last iterate, while the negative theorem concerns a different algorithm
    class; the apparent seam is a semantic change, not an adjacent theorem gap.
25. **Evidence confidence:** high on theorem loci and G7 risk; medium on whether
    a narrower natural code class exists outside current results.
26. **Gate-by-gate result:** G1 PASS; G2 PASS; G3 PASS only after fixing gradient
    feedback and linear games; G4 **FAIL** for an unrestricted code property;
    G5 PASS in the finite-game model; G6 PASS for restricted kernels; G7
    **FAIL**; G8 PASS; G9 PASS at the two-bridge target; G10 **FAIL** for rate-
    only or linear-kernel versions.
27. **Preliminary disposition:** `CLOSED — NONNATIVE CHARACTERIZER/DOUBLE-BRIDGE/COLLISION`.

## Ledger conclusion

No record passes G1--G10.  Therefore the Round 3 formulation-audit set is empty.
The remaining seven fronts were rejected before a 27-field record was warranted
and are documented in `NEGATIVE_FINDINGS.md`; no filler ID was created.
