# Round-7 Unranked Synthesis Input Set

Exactly two gaps clear M0--M7.  They are unranked mapping inputs, not Programs,
Ideas, candidate theorems, novelty claims, or authorization to synthesize.

## R7-G01

1. **Gap ID:** `R7-G01`.
2. **Domain:** exact learning--unlearning; central memory complexity.
3. **ML question:** which concept-class structure determines how much central
   state a learner must retain to answer arbitrary exact deletion requests?
4. **Why ICLR cares:** deletion guarantees turn an ordinary learner into a
   stateful system; VC-efficient learning can still require linear retained
   information, so the boundary changes system design and privacy claims.
5. **Source A and exact locus:** Cherapanamjeri et al. (COLT 2025), Theorem
   4.3 gives the central lower bound in terms of eluder dimension; Appendix D.3
   links central unlearning to version-space compression.
6. **Source B or missing-theorem locus:** the same paper, Theorem 4.5 gives a
   star-number upper only in the stronger ticketed model; Open Problem 1 asks
   for a central scheme polynomial in eluder dimension and logarithmic ambient
   factors.  Ghoroi et al. (COLT 2023) supplies the ticketed-model ancestor.
7. **Exact tension:** eluder dimension is necessary for central exact
   realizability unlearning, but the known broadly comparable positive result
   changes the memory interface by distributing tickets; no inspected central
   upper or separating structural parameter closes the interval.
8. **Shared model/access audit:** lower and open problem use a finite concept
   class, an initial labeled dataset, a centralized retained bit string,
   arbitrary deletion subsets, and exact post-deletion realizability/ERM.  The
   ticketed theorem is explicitly marked as an adjacent stronger-access result.
9. **Native inputs:** explicit finite domain/class or an ERM representation;
   initial labeled multiset; later identities of points to delete; retained
   central state produced at training time.
10. **Unavailable information:** deleted examples after deletion except what is
    encoded in the state; future deletion subset at training time; per-example
    tickets; oracle knowledge of a smallest sufficient state.
11. **Mathematical objects and dimensions:** incidence matrix
    `A in {0,1}^{|H| x |X|}`; dataset multiplicity vector; version space
    `V(D) subseteq H`; state `S(D) in {0,1}^b`; deletion operator on arbitrary
    subsets; finite VC, eluder, star and hollow-star dimensions.
12. **Target risk/utility:** exact correctness of realizability testing (and the
    source-backed white-box ERM lift) after every allowed deletion, with minimum
    worst-case retained bits; no predictive test-error proxy is substituted.
13. **Randomness and limits:** the core exact task is worst-case; randomized
    schemes require their stated success convention.  First fix a finite class
    and sample size, quantify over data/deletions, then study dimension-growing
    sequences and `n -> infinity`.
14. **Why this is not a false contradiction:** the claim is a necessity versus
    missing central sufficiency gap, not a contradiction.  Ticketed and bounded-
    deletion theorems are not imported as central schemes.
15. **Prospective theorem form:** sharp characterization comprising a central
    positive regime and a matching structural obstruction.
16. **Candidate controlling mechanism:** distinguishability of future
    deletion traces through the refinement geometry of version spaces; eluder
    depth is the current necessary proxy, not assumed sufficient.
17. **Smallest representative family:** dimension-growing finite
    concept--point incidence systems with explicit version spaces, exact central
    state, arbitrary deletions and growing eluder depth.
18. **Mechanism-preservation audit:** the family retains the same central state,
    exact deletion quantifier, class structure and memory target.  It does not
    replace them with ticketed storage, bounded deletions or approximate output.
19. **Positive decision certificate type:** a uniform central compression and
    update construction controlled by an observable/declared combinatorial
    class quantity on the full growing family.
20. **Negative decision certificate type:** a deletion-trace counting or
    communication family whose proposed structural dimensions remain small
    while any central state is large.
21. **Required lift:** one class-structural bridge from deletion-trace/version-
    space geometry to central compression or separation; the realizability-to-
    white-box-ERM step is explicitly source-backed.
22. **One-bridge ledger:** structural compression/separation is nonstandard;
    finite encoding, state counting and the cited ERM reduction are templates;
    no agnostic, neural or systems-transfer claim is included.
23. **Closest theorem lineage:** Cherapanamjeri et al. 2025 central lower,
    ticketed upper and bounded-deletion results; Ghoroi et al. 2023 ticketed
    learning--unlearning; stability-based unlearning is adjacent but uses a
    different exactness/memory accounting.
24. **Routine-composition risk:** eluder lower plus ticketed star upper cannot
    be composed because the ticket interface stores sample-specific information.
    Standard sample compression does not automatically support arbitrary
    deletions.  No routine composition was certified.
25. **Assumption realism:** finite classes and exact deletion are restrictive
    but native to a foundational unlearning boundary; the gap makes no claim
    about deep approximate unlearning.
26. **Compute requirement:** theorem-level combinatorics and CPU-scale exact
    incidence examples are sufficient for later auditing; no GPU evidence is
    needed.  No computation is performed in Phase 1R7.
27. **Strongest counterexample route:** construct finite classes with small
    eluder/VC descriptions but exponentially many post-deletion version-space
    distinctions that no small central state can resolve.
28. **Most dangerous reviewer sentence:** “This only restates an explicit open
    problem, and the bridge may reduce to classical dynamic data structures or
    sample compression without a new ML consequence.”
29. **Historical non-reopening comparison:** unlike R5 data-attribution forks,
    the object is not influence valuation or retraining approximation; it is
    exact central retained-state complexity under future deletions.  It is not
    any R6 optimizer/scaling mechanism.
30. **Evidence confidence by field:** source identity/full text high; native
    object high; exact open residual high; representative-family audit
    medium-high; one-bridge status medium; no-collision conclusion medium and
    carries zero novelty credit; paper floor medium.
31. **Mapping disposition:** `MAP-SURVIVOR FOR FUTURE SYNTHESIS`.
32. **Missing evidence:** a synthesis round must still compare dynamic data-
    structure/communication ancestors theorem-by-theorem and test whether the
    central bridge genuinely yields a paper-level positive/negative stack.

## R7-G02

1. **Gap ID:** `R7-G02`.
2. **Domain:** distribution-free sequential prediction with abstention under
   adaptive clean-label injections.
3. **ML question:** does finite VC dimension suffice for reliable sublinear
   prediction/abstention error when the clean distribution is unknown and the
   injector adapts to the learner, or is another structural boundary necessary?
4. **Why ICLR cares:** deployed predictors face mostly in-distribution traffic
   mixed with reactive out-of-distribution inputs; safe abstention is meaningful
   only if guarantees retain the same feedback channel and do not assume the
   deployment marginal is known.
5. **Source A and exact locus:** Yu--Blanchard (COLT 2026), main results give
   general finite-VC guarantees for an oblivious adversary and adaptive
   guarantees under a stronger finite reduction-type dimension; their
   conclusion explicitly asks for the adaptive all-finite-VC case.
6. **Source B or missing-theorem locus:** Goel et al. (NeurIPS 2023), main
   theorem gives VC-controlled error when the clean marginal is known and only
   restricted unknown-marginal classes otherwise.  Edelman--Goel
   (arXiv:2602.20111), main lower/upper results prove an `Omega(sqrt(T))`
   unknown-marginal lower at VC one and positive robust-witness/certificate
   regimes, without deciding universal sublinearity for every finite-VC class.
7. **Exact tension:** general finite-VC learnability survives unknown marginal
   under oblivious injections, while adaptive injections are controlled only
   for structurally narrower classes; current lower bounds force polynomial
   error but not linear impossibility, leaving learnability versus structural
   obstruction unresolved in a common interface.
8. **Shared model/access audit:** all decisive sources use a realizable fixed
   target concept, clean-label injections, sequential labeled observations,
   label-or-abstain actions and a combined error.  Known versus unknown marginal
   and oblivious versus adaptive injector are explicit axes rather than blended
   claims.
9. **Native inputs:** class `H`; horizon; observed labeled stream; learner's
   private randomness; past actions/outcomes.  A clean round is an i.i.d. draw
   from an unknown marginal and an injected point is chosen through the stated
   adaptive filtration.
10. **Unavailable information:** clean marginal or its sampling oracle; clean
    versus injected round indicator at decision time; target concept; future
    injections; certificate dimension unless derivable from the declared class.
11. **Mathematical objects and dimensions:** concept class
    `H subseteq {0,1}^X`; `VC(H)=d<infinity`; filtration `F_{t-1}`; adaptive
    injection kernel; learner map to `{0,1,abstain}`; robust witness/certificate
    sets and class trees; cumulative combined error through `T`.
12. **Target risk/utility:** mistakes on answered injected/clean rounds plus
    abstentions on clean rounds under the source convention; seek a sublinear
    versus linear boundary, not calibration or selective risk after the fact.
13. **Randomness and limits:** clean points and learner may be random; adversary
    is adaptive under the source timing.  Fix class/distribution, quantify over
    adaptive strategies, take learner expectation/high-probability as declared,
    and study `T -> infinity`; class sequences may grow while each VC dimension
    remains finite.
14. **Why this is not a false contradiction:** no claim equates known and
    unknown marginal or oblivious and adaptive adversaries.  The residual is the
    unfilled adaptive/unknown cell explicitly left after aligning the axes.
15. **Prospective theorem form:** sharp positive/impossibility characterization
    of the adaptive distribution-free cell, with a structural regime boundary.
16. **Candidate controlling mechanism:** existence of adaptive robust
    prediction certificates/witnesses that remain sound under contaminated
    histories; finite VC alone may or may not imply the needed property.
17. **Smallest representative family:** dimension-growing finite clean-label
    concept-class trees played against the exact adaptive injection channel with
    unknown clean marginal and native abstention feedback.
18. **Mechanism-preservation audit:** the family retains adaptive feedback,
    marginal ignorance, round uncertainty and the combined-error accounting.
    An oblivious sequence or known-marginal sampler is disallowed.
19. **Positive decision certificate type:** a finite-VC-implied adaptive
    certificate/reduction yielding a sublinear combined-error strategy on the
    growing family.
20. **Negative decision certificate type:** an explicit finite-VC class,
    unknown marginal and adaptive strategy forcing linear combined error for
    every learner under the same timing.
21. **Required lift:** one structural bridge between finite VC (or a precisely
    identified refinement) and adaptive robust certifiability; existing online
    potential/reduction and adversarial lower-bound templates are source-backed.
22. **One-bridge ledger:** structural implication/separation is nonstandard;
    online aggregation, martingale control and transcript/Yao lower templates
    are existing; no separate foundation-model or selective-calibration lift is
    required.
23. **Closest theorem lineage:** Goel--Hanneke--Moran--Shetty 2023;
    Yu--Blanchard 2026; Edelman--Goel 2026; neighboring robust inference and
    smoothed-online learning use different corruption/timing assumptions.
24. **Routine-composition risk:** oblivious-to-adaptive conversion is not
    standard because the injector correlates with learner state; known-marginal
    VC control cannot be composed with marginal estimation under unbounded
    adaptive injections.  The 2026 robust-witness results cover structured
    dimensions, not all finite-VC classes.
25. **Assumption realism:** clean-label realizability is a strong but explicit
    foundational model.  Marginal ignorance and adaptivity make the interface
    more operational than known-distribution guarantees; no latent corruption
    labels are added.
26. **Compute requirement:** combinatorial/online analysis and finite exact
    adversarial trees suffice for later synthesis auditing; no large experiment
    is required.  No computation is performed here.
27. **Strongest counterexample route:** a finite-VC class with indefinitely
    branching indistinguishable clean/adversarial histories that destroys every
    small robust witness and converts adaptivity into linear combined error.
28. **Most dangerous reviewer sentence:** “The all-finite-VC question may be
    false for a pathological class, while positive structured-class results are
    already covered by certificate/inference dimensions; either branch could be
    a narrow combinatorics note rather than an ICLR paper.”
29. **Historical non-reopening comparison:** this is not TTA, conformal
    validity--informativeness, G02 verifier selection, or G07 offline selection.
    It has a sequential labeled-stream interface and an adaptive injection
    filtration absent from those deaths.
30. **Evidence confidence by field:** source identity/full text high; native
    object high; open adaptive cell high; representative-family audit high;
    one-bridge status medium; no-collision conclusion medium and zero novelty
    credit; paper floor medium-high if the structural boundary is two-sided.
31. **Mapping disposition:** `MAP-SURVIVOR FOR FUTURE SYNTHESIS`.
32. **Missing evidence:** synthesis must determine whether certificate/reduction
    dimensions already give an equivalent characterization through a routine
    ancestor, and whether either universal-positive or finite-VC-impossibility
    branch can support a full structural consequence.

## Pairwise distinctness

| Axis | R7-G01 | R7-G02 |
|---|---|---|
| ML problem | exact deletion | reliable sequential prediction |
| Native information | initial dataset plus later deletion identities and retained state | labeled online stream plus action history; unknown clean marginal |
| Mathematical object | version-space/deletion-trace incidence system | adaptive concept-class/certificate tree |
| Target | central bits after arbitrary deletions | cumulative mistakes plus erroneous abstentions |
| Decisive mechanism | future deletion distinguishability | feedback-robust prediction certificates |
| Negative branch | central state lower bound | adaptive linear-error strategy |
| Closest community | unlearning, compression, data structures | online learning, selective prediction, adversarial robustness |

The gaps share neither a central bridge nor an application-only relabeling.
