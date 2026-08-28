# SCIENTIFIC-RESET-R5 Program Candidates

**Generation status:** six Candidates generated simultaneously after the
bounded source read. No Candidate is a selected Idea. All Main Theorems below
are `CONJECTURAL / UNPROVED / NOT NOVELTY-AUDITED` at generation time.

## R5-P01

1. **Program ID:** `R5-P01`.
2. **ML phenomenon:** fixed sinusoidal positional codes can support short
   retrieval yet alias at longer contexts.
3. **Why ICLR cares:** long-context claims depend on whether attention can
   continue distinguishing positions beyond the training window.
4. **Exact mathematical model:** one-layer shared-key attention with
   `PE(t)=(cos(2πa_jt/q_j),sin(2πa_jt/q_j))_{j=1}^m`, integer positions, and a
   fixed-index retrieval task containing two candidate tokens.
5. **Learner/algorithm:** deterministic attention map with learned shared
   content/key/value maps and scalar logit scale `β`.
6. **Information/access model:** token contents, declared PE, causal prefix,
   and training examples up to length `N`; no index oracle beyond PE.
7. **Observable quantities:** minimal PE period `Q`, finite-window separation
   `δ_L`, target attention mass, and retrieval error.
8. **Target conclusion:** a necessity/sufficiency boundary for positional
   distinguishability in long-context retrieval.
9. **Candidate Main Theorem:** `CONJECTURAL / UNPROVED / NOT NOVELTY-AUDITED`.
   For rational frequencies with minimal common period `Q`, (a) there is a
   swap-paired retrieval distribution at length `Q+1` on which every declared
   model has error at least `1/2`; and (b) whenever the target logit exceeds all
   `L-1` distractors by `βδ_L`, its attention mass is at least
   `[1+(L-1)e^{-βδ_L}]^{-1}`. A paper theorem would extend the obstruction to
   approximate recurrence for real frequencies and identify the transition
   `βδ_L≈log L`.
10. **Candidate theorem quantifiers:** for every `m≥1`, rational frequency
    tuple and shared attention map, there exists a legal swap-paired task;
    the positive bound holds for every `L≥2`, `β≥0`, `δ_L≥0`. The lower branch
    is population/infinite-data and therefore not an optimization claim.
11. **Existing theory predicts X:** length generalization through limiting
    program identification, attention concentration, or finite simulation.
12. **Proposed result Y:** positional arithmetic itself imposes a computable
    long-context failure horizon and a matching finite-window margin condition.
13. **Controlling mechanism Z:** the positional collision profile
    `(Q,δ_L)`.
14. **Why surprising:** zero training error and arbitrary data do not remove an
    exact representational alias induced by the deployed positional interface.
15. **Natural witness:** duplicated marker tokens separated by one common PE
    period, with opposite values and a query requesting the earlier marker.
16. **Closest primary works:** R5-S01--R5-S04.
17. **Exact difference from closest work:** sampled sources do not state the
    rational-period swap lower bound paired with the same code's finite-window
    concentration condition.
18. **Historical-lineage distinction:** no algorithm-switch selector,
    universal minimal history, graph PE, or attention/MLP access mismatch; the
    object is an explicit arithmetic positional code.
19. **Parameter sanity boundaries:** `Q=1` gives immediate collision; `m=1`
    is legal; `β=0` gives uniform attention; `δ_L=0` gives no concentration;
    the impossibility persists at zero noise and infinite data. No learning
    rate or initialization claim is made.
20. **Minimal legal instance:** one frequency `2π/2`, positions `0,2`, two
    binary values, and one query.
21. **Bridge B1:** exact rational-period/approximate Diophantine recurrence of
    the PE map.
22. **Bridge B2:** turn a PE collision/separation into a swap
    indistinguishability lower bound and a softmax mass bound.
23. **Why B1/B2 are coupled:** both conclusions are indexed by the same
    collision profile; stronger recurrence weakens exactly the margin used by
    B2.
24. **Full dependency graph:** PE arithmetic -> collision/separation ->
    attention symmetry/concentration -> retrieval lower/upper -> task-family
    consequence.
25. **Primary proof route:** common-period identity, group action swapping the
    two candidates, then a one-line softmax denominator comparison.
26. **Adversarial falsifier:** construct a declared model that breaks the swap
    using information not represented in PE; if it remains within the access
    model, the theorem is false.
27. **B1 probe:** prove the exact period and enumerate the minimal period for
    small rational tuples.
28. **B2 probe:** prove equality of outputs on the swap pair and the exact
    attention-mass inequality.
29. **Positive certificates:** symbolic period identity plus exact swap error
    `1/2`; exact mass inequality.
30. **Negative certificates:** one legal counterexample to either immutable
    statement.
31. **Inconclusive condition:** only an approximate real-frequency recurrence
    bound without a valid retrieval consequence.
32. **CPU/symbolic validation:** rational phase-table enumeration only; not a
    proof substitute.
33. **Strongest Reviewer-2 attack:** the model class is too restricted and the
    phenomenon is already implicit in positional-encoding folklore.
34. **Kill condition:** direct theorem collision, access-model symmetry false,
    or any lift requiring a new representation-learning breakthrough.
35. **Paper-floor story:** sharp arithmetic boundary, impossibility and
    sufficiency, plus positional-frequency design implication.
36. **Expected complete-paper value:** potentially high if the exact kernel
    extends to approximate recurrence and common causal architectures; low if
    it remains a two-token one-layer counterexample.

## R5-P02

1. **Program ID:** `R5-P02`.
2. **ML phenomenon:** softmax attention dilutes a fixed retrieval margin as
   context length grows.
3. **Why ICLR cares:** attention concentration is central to long-context
   reasoning reliability.
4. **Exact mathematical model:** one target logit and `L-1` distractor logits
   separated by a fixed margin.
5. **Learner/algorithm:** standard softmax attention.
6. **Information/access model:** logits and values only.
7. **Observable quantities:** margin, scale, length, target mass.
8. **Target conclusion:** `log L` is necessary and sufficient for constant
   target mass.
9. **Candidate Main Theorem:** `CONJECTURAL / UNPROVED / NOT
   NOVELTY-AUDITED`; target mass is bounded by elementary softmax ratios and
   changes at margin `log L`.
10. **Candidate theorem quantifiers:** all `L≥2`, all real logits, fixed target
    margin; includes `L=2`, zero margin, and infinite data.
11. **Existing theory predicts X:** attention concentration governs length
    generalization.
12. **Proposed result Y:** an explicit dilution exponent.
13. **Controlling mechanism Z:** logit margin minus `log L`.
14. **Why surprising:** a seemingly positive fixed margin becomes useless.
15. **Natural witness:** equal distractor logits.
16. **Closest primary works:** R5-S02 and R5-S03.
17. **Exact difference from closest work:** only a stripped-down specialization
    of their attention-concentration/simulation analysis.
18. **Historical-lineage distinction:** no selector, but the mathematical
    object is generic softmax concentration.
19. **Parameter sanity boundaries:** `β=0`, `L=2`, zero gap and unbounded gap
    are elementary; no optimizer dependence.
20. **Minimal legal instance:** one target and one distractor.
21. **Bridge B1:** softmax denominator bound.
22. **Bridge B2:** `NONE`.
23. **Why B1/B2 are coupled:** not applicable.
24. **Full dependency graph:** margin -> softmax ratio -> mass.
25. **Primary proof route:** divide numerator and denominator by target
    exponential.
26. **Adversarial falsifier:** heterogeneous distractors with only an average
    margin.
27. **B1 probe:** exact ratio calculation.
28. **B2 probe:** `NONE`.
29. **Positive certificates:** exact inequality.
30. **Negative certificates:** source-equivalent formulation or failure under
    stated margin.
31. **Inconclusive condition:** numerical concentration only.
32. **CPU/symbolic validation:** unnecessary.
33. **Strongest Reviewer-2 attack:** this is a textbook softmax fact.
34. **Kill condition:** G4 or G7 failure.
35. **Paper-floor story:** none without a new, independent learned-margin
    theorem.
36. **Expected complete-paper value:** below bar on current evidence.

## R5-P03

1. **Program ID:** `R5-P03`.
2. **ML phenomenon:** small score loss may misrepresent mixture weights.
3. **Why ICLR cares:** mode proportions encode uncertainty and minority
   coverage.
4. **Exact mathematical model:** Gaussian mixtures along a VP diffusion and a
   weighted DSM loss.
5. **Learner/algorithm:** score estimator and reverse sampler.
6. **Information/access model:** samples and noised-score training pairs; no
   mixture labels at inference.
7. **Observable quantities:** DSM loss, noise schedule, mixture-weight error.
8. **Target conclusion:** an annealed sensitivity index characterizes
   mode-weight recovery.
9. **Candidate Main Theorem:** `CONJECTURAL / UNPROVED / NOT
   NOVELTY-AUDITED`; parameter error is DSM loss divided by an annealed
   sensitivity, with a matching lower regime.
10. **Candidate theorem quantifiers:** mixtures in any dimension, weights away
    from 0/1, declared schedule and finite second moments.
11. **Existing theory predicts X:** aggregate score error controls sampling
    discrepancy.
12. **Proposed result Y:** a parameter-specific recovery coefficient.
13. **Controlling mechanism Z:** score sensitivity across noise levels.
14. **Why surprising:** intermediate noise can reveal a parameter invisible at
    the data score.
15. **Natural witness:** two separated Gaussians with changing weight.
16. **Closest primary works:** R5-S05--R5-S09, especially R5-S08.
17. **Exact difference from closest work:** none remaining at theorem level;
    R5-S08 defines DSSI and proves this recovery statement.
18. **Historical-lineage distinction:** distinct from diffusion-versus-flow,
    but direct current-work collision controls.
19. **Parameter sanity boundaries:** vanishing component weight and infinite
    separation make sensitivity singular; these are already handled as
    regimes in closest work.
20. **Minimal legal instance:** one-dimensional two-Gaussian mixture.
21. **Bridge B1:** score-sensitivity lower bound.
22. **Bridge B2:** parameter-recovery conversion.
23. **Why B1/B2 are coupled:** same sensitivity index.
24. **Full dependency graph:** noising -> sensitivity -> recovery.
25. **Primary proof route:** relative Fisher information and minimax testing.
26. **Adversarial falsifier:** schedule with vanishing sensitivity.
27. **B1 probe:** Gaussian integral.
28. **B2 probe:** two-point testing.
29. **Positive certificates:** exact lower/upper comparison.
30. **Negative certificates:** direct collision.
31. **Inconclusive condition:** different name for DSSI.
32. **CPU/symbolic validation:** one-dimensional quadrature would be
    heuristic.
33. **Strongest Reviewer-2 attack:** already done in July 2026.
34. **Kill condition:** direct/equivalent prior-work collision.
35. **Paper-floor story:** occupied.
36. **Expected complete-paper value:** zero as an independent Program.

## R5-P04

1. **Program ID:** `R5-P04`.
2. **ML phenomenon:** the scope at which load balancing is computed can erase
   or preserve expert specialization.
3. **Why ICLR cares:** modern MoEs balance routers at micro-, accumulation-, or
   global-batch scope, with major specialization and systems consequences.
4. **Exact mathematical model:** two equally likely domains `z∈{-1,+1}`;
   soft gate `g(z)=((1+tz)/2,(1-tz)/2)`, `t∈[-1,1]`; two experts output
   `(+a,-a)`; target `y=z`; objective
   `E(y-at z)^2+μa^2+λ(B_scope-B_global)`, `μ>0`, `λ≥0`.
5. **Learner/algorithm:** population minimization over observable gate contrast
   `t` and expert amplitude `a`.
6. **Information/access model:** domain-conditioned tokens, soft routing
   probabilities, task loss, and batch-scope routing averages; no latent expert
   labels or proper-routing oracle.
7. **Observable quantities:** conditional routing mean, global routing mean,
   conditional-variance penalty, specialization `t^2`, loss.
8. **Target conclusion:** an exact phase diagram linking balancing scope,
   strength, task geometry and specialization.
9. **Candidate Main Theorem:** `CONJECTURAL / UNPROVED / NOT
   NOVELTY-AUDITED`. Generally, scoped-minus-global quadratic balance equals a
   conditional-variance operator, and its generalized eigenvalues against the
   task-curvature operator determine symmetry breaking. In the exact two-domain
   kernel, minimizing over `a` yields
   `Fλ(t)=μ/(t²+μ)+(λ/2)t²`; global minimizers satisfy `t²=0` when
   `λ≥2/μ`, `t²=1` when `λ≤2μ/(1+μ)²`, and
   `t²=sqrt(2μ/λ)-μ` otherwise.
10. **Candidate theorem quantifiers:** kernel statement for every `μ>0`,
    `λ≥0`, `t∈[-1,1]`; general statement for finite domains, explicit scope
    sigma-field and quadratic gate proxy. Zero noise and infinite data are the
    intended population setting. There is no learning-rate claim.
11. **Existing theory predicts X:** balancing avoids collapse, while empirical
    work reports that narrow-scope balance suppresses domain specialization.
12. **Proposed result Y:** balance scope is an exact conditional-variance
    regularizer with sharp specialization regimes.
13. **Controlling mechanism Z:** the spectrum of within-scope routing
    variance relative to task curvature.
14. **Why surprising:** both global and micro objectives can report perfect
    aggregate utilization while imposing opposite costs on task-aligned
    routing.
15. **Natural witness:** two domains, two soft experts, and per-domain versus
    global balancing.
16. **Closest primary works:** R5-S10--R5-S12.
17. **Exact difference from closest work:** Qiu et al. give formulas and
    large-model evidence for balance scope, but the sampled source does not
    give the conditional-variance identity plus sharp population phase
    diagram; Guo et al. propose extra losses rather than characterize scope.
18. **Historical-lineage distinction:** not pMoE proper routing, hard top-`l`,
    frozen experts, routing proxy, or R4-C02 repair; every variable is native
    to a differentiable soft MoE objective.
19. **Parameter sanity boundaries:** `μ→0` is singular and excluded;
    `λ=0` gives full specialization; `λ→∞` gives symmetry; `t=0,1` are included;
    equal domain mass is part of the kernel, not hidden generality.
20. **Minimal legal instance:** exactly the two-domain scalar model above.
21. **Bridge B1:** scoped-minus-global balance is conditional routing variance.
22. **Bridge B2:** task-versus-variance generalized curvature gives the
    specialization bifurcation/phase diagram.
23. **Why B1/B2 are coupled:** B1 produces precisely the quadratic operator
    whose spectrum controls B2; neither introduces a second object.
24. **Full dependency graph:** scope sigma-field -> variance operator ->
    reduced objective -> eigen/derivative sign -> specialization regime ->
    batch-scope design rule.
25. **Primary proof route:** conditional-expectation Pythagorean identity;
    eliminate expert amplitudes; solve a one-dimensional convex problem in
    `x=t²`; lift by generalized eigen-decomposition.
26. **Adversarial falsifier:** a legal soft-MoE instance where identical
    variance spectra have different symmetry-breaking thresholds due to an
    uncontrolled higher-order term.
27. **B1 probe:** prove the exact variance identity for vector gates.
28. **B2 probe:** prove the complete scalar phase diagram and exact boundary
    behavior.
29. **Positive certificates:** symbolic identity and derivative-sign proof for
    all legal `μ,λ`.
30. **Negative certificates:** a valid parameter pair contradicting any regime
    or a direct prior theorem with the same inputs and conclusion.
31. **Inconclusive condition:** only numerical bifurcation curves or an
    identity without a nontrivial phase boundary.
32. **CPU/symbolic validation:** rational grid checks of minimizers and
    derivative signs, explicitly secondary to analysis.
33. **Strongest Reviewer-2 attack:** this is a stylized quadratic proxy whose
    lift to real LBL/top-k training may require another breakthrough.
34. **Kill condition:** the finite-domain lift needs hard-routing/proper-routing
    assumptions, a third bridge, or the exact phase boundary is collided.
35. **Paper-floor story:** characterization, sharp phase boundary, negative
    overspecialization regime, and a practical balancing-scope design rule.
36. **Expected complete-paper value:** credible only if the same spectral
    mechanism extends to finite-domain soft gates without a third insight;
    otherwise the scalar theorem is a useful but sub-paper result.

## R5-P05

1. **Program ID:** `R5-P05`.
2. **ML phenomenon:** finite embedding rank forces contrastive classes to merge.
3. **Why ICLR cares:** representation width is a core design choice.
4. **Exact mathematical model:** rank-`d` PSD Gram optimization on an
   augmentation similarity graph under InfoNCE.
5. **Learner/algorithm:** population contrastive minimizer.
6. **Information/access model:** augmentation pairs and negatives.
7. **Observable quantities:** graph spectrum, Gram rank, downstream separation.
8. **Target conclusion:** a graph-eigenvalue rank transition.
9. **Candidate Main Theorem:** `CONJECTURAL / UNPROVED / NOT
   NOVELTY-AUDITED`; rank truncation merges components according to a spectral
   threshold and causes downstream error.
10. **Candidate theorem quantifiers:** finite graphs, all `1≤d<n`, exact
    population objective; singular eigenvalue ties require set-valued output.
11. **Existing theory predicts X:** contrastive learning is spectral clustering
    and embeddings have dimension bounds.
12. **Proposed result Y:** a finite-rank phase boundary.
13. **Controlling mechanism Z:** augmentation-graph eigenvalues.
14. **Why surprising:** increasing data can change which classes survive rank
    truncation.
15. **Natural witness:** three-block augmentation graph with `d=1,2`.
16. **Closest primary works:** R5-S13--R5-S16.
17. **Exact difference from closest work:** residual is at most a standard
    rank-constrained specialization of existing spectral/dimension theory.
18. **Historical-lineage distinction:** not optimizer-dependent neural
    collapse, but still directly occupied by current contrastive theory.
19. **Parameter sanity boundaries:** `d=1`, `d≥rank`, eigenvalue ties, zero
    augmentation edges.
20. **Minimal legal instance:** three graph blocks and rank one.
21. **Bridge B1:** InfoNCE-to-spectral reduction.
22. **Bridge B2:** rank-constrained spectral allocation.
23. **Why B1/B2 are coupled:** same Gram spectrum, but B1 is already supplied
    by prior work.
24. **Full dependency graph:** graph -> spectral program -> rank truncation ->
    downstream separation.
25. **Primary proof route:** KKT/eigendecomposition.
26. **Adversarial falsifier:** nonlinear embeddings beating the PSD truncation
    model.
27. **B1 probe:** reproduce spectral equivalence.
28. **B2 probe:** exact three-block KKT.
29. **Positive certificates:** exact rank transition.
30. **Negative certificates:** direct/equivalent collision.
31. **Inconclusive condition:** numerical SDP only.
32. **CPU/symbolic validation:** small PSD programs.
33. **Strongest Reviewer-2 attack:** standard spectral truncation after an
    already-published equivalence.
34. **Kill condition:** G4/G7 failure.
35. **Paper-floor story:** absent without a new non-spectral bridge.
36. **Expected complete-paper value:** below current bar.

## R5-P06

1. **Program ID:** `R5-P06`.
2. **ML phenomenon:** verifier-free repeated revision can improve or amplify
   errors.
3. **Why ICLR cares:** test-time self-correction is widely used to spend
   sequential inference compute.
4. **Exact mathematical model:** a two-state correctness Markov kernel with
   incorrect-to-correct probability `u` and correct-to-incorrect probability
   `v`.
5. **Learner/algorithm:** iterate the same self-revision kernel.
6. **Information/access model:** previous answer and prompt-visible internal
   critique only; correctness is an analysis state, not a test-time oracle.
7. **Observable quantities:** population accuracy by round and transition
   frequencies in labeled evaluation.
8. **Target conclusion:** exact improvement, equilibrium, and oscillation
   regimes.
9. **Candidate Main Theorem:** `CONJECTURAL / UNPROVED / NOT
   NOVELTY-AUDITED`; `p_{t+1}=u+(1-u-v)p_t` with the corresponding closed form
   and sign regimes.
10. **Candidate theorem quantifiers:** all `u,v∈[0,1]`, `p_0∈[0,1]`, integer
    `t≥0`; boundary `u+v∈{0,1,2}` included.
11. **Existing theory predicts X:** self-correction may improve or degrade.
12. **Proposed result Y:** a complete finite-state phase diagram.
13. **Controlling mechanism Z:** `1-u-v` and equilibrium `u/(u+v)`.
14. **Why surprising:** oscillation is possible when `u+v>1`.
15. **Natural witness:** a model that flips its answer aggressively.
16. **Closest primary works:** R5-S17--R5-S20, especially R5-S19.
17. **Exact difference from closest work:** none material; R5-S19 already gives
    the affine accuracy recursion, while the derivation is elementary.
18. **Historical-lineage distinction:** no verifier selection, but the object
    is still occupied.
19. **Parameter sanity boundaries:** all zero/one cases are explicit; no
    hidden labels at inference.
20. **Minimal legal instance:** two states.
21. **Bridge B1:** Markov recursion.
22. **Bridge B2:** `NONE`.
23. **Why B1/B2 are coupled:** not applicable.
24. **Full dependency graph:** transition matrix -> closed form -> regimes.
25. **Primary proof route:** diagonalize a `2×2` stochastic matrix.
26. **Adversarial falsifier:** history-dependent revision invalidates the
    homogeneous Markov abstraction.
27. **B1 probe:** exact recursion.
28. **B2 probe:** `NONE`.
29. **Positive certificates:** analytic closed form.
30. **Negative certificates:** direct collision or non-Markov witness.
31. **Inconclusive condition:** fitted curve only.
32. **CPU/symbolic validation:** unnecessary.
33. **Strongest Reviewer-2 attack:** already published and mathematically
    elementary.
34. **Kill condition:** G4/G7 failure.
35. **Paper-floor story:** absent.
36. **Expected complete-paper value:** below bar.

## Simultaneous-generation and distinctness audit

The six objects are, respectively, PE arithmetic, generic softmax dilution,
diffusion parameter sensitivity, load-scope conditional variance, contrastive
rank geometry, and revision-kernel dynamics. P01 and P02 share a stratum but
not an object or bridge: arithmetic aliasing versus generic denominator
dilution. No Candidate is a renamed historical ID. No failed Candidate is
replaced.

