# Three simultaneous formulation cards

Status: **FROZEN simultaneously before probes**.  There is no fourth slot.
Every main theorem below is `ASPIRATIONAL / UNPROVED` and carries no novelty or
priority credit.

## F1 — Curriculum equivalence and gate-event decomposition

1. **Exact research question:** For which same-multiset curriculum words does
   the common model have identical activation itineraries, dataset predictions,
   or terminal risk, and can every difference be split exactly into a
   fixed-cell order term and a gate-event term?
2. **Candidate Main Theorem:** `ASPIRATIONAL / UNPROVED`—for any strict-margin
   initialization region and finite horizon, adjacent swaps admit an exact
   polynomial commutator plus gate-event decomposition; vanishing reachable
   functional swap residues is necessary and sufficient for curriculum
   equivalence, and a legal matched-standard witness has zero fixed-cell summary
   but nonzero gate-event/terminal-risk residue.
3. **Quantifiers:** all rational datasets and rational $\eta$ in an explicitly
   bounded stability interval; all $d,m,n$ in the envelope; every finite word
   with the same multiplicities; every parameter in a stated strict-margin
   region; equality refers separately to itinerary, $\Phi_D$, or $L_D$.
4. **Theorem type:** sharp characterization plus positive/negative boundary.
5. **Source-native motivation:** samplewise SGD and finite curricula are native;
   fixed-gate and smooth finite-sum order theories are verified ancestors.
6. **Existing explanation:** noncommuting component-gradient maps and weighted
   exposure.
7. **Proposed controlling object:** the reachable functional adjacent-swap
   residue, decomposed using $P_i^G$ and explicit guard violations.
8. **Natural witness:** two or three ordinary rational training samples under
   two permutations, with no neuron labels and an open initialization box.
9. **Minimal legal instance:** $d=1,m=1,n=2$, train $a,w,b$; a width-two case is
   required before any paper-level lift.
10. **Parameter boundaries:** zero/nonzero bias, strict/equality gates, one/two
    epochs, LR before/at/after the first guard crossing.
11. **Bridge B1:** exact guarded-map decomposition and equivalence under adjacent
    transpositions.
12. **Bridge B2:** matched standard-reduction witness with a function-level
    consequence; `NONE` only if B1 itself supplies this witness.
13. **Dependency graph:** maps and guards -> swap decomposition -> matched
    witness -> equivalence theorem -> representation/risk consequence.
14. **Standard-reduction candidate:** incremental-gradient commutators, BCH,
    branch-map composition and GDLN fixed gates.
15. **Exact reduction map:** on a prescribed gate matrix, replace $U_i$ by
    $P_i^G$; its adjacent-swap difference is an ordinary polynomial-map
    commutator.
16. **Where reduction fails:** only if two native systems have identical
    fixed-cell summaries yet different endogenous guard events and functions.
17. **ML-specific witness:** same data, initial loss/Hessian, fixed-cell summary
    and LR multiset but different ReLU itineraries and terminal predictions.
18. **Proof probe:** derive the exact sample maps and two-sample decomposition;
    search symbolically for the matched witness.
19. **Falsifier:** prove every proposed extra term is just actual branch-map
    composition or exhibit same gate-event summary with different outcomes.
20. **Positive certificate:** symbolic identity plus an independently checked
    open-cell matched witness with nonzero terminal-risk gap.
21. **Negative certificate:** exact reduction of all derived content to a
    standard guarded polynomial composition, or contradiction of the candidate
    equivalence.
22. **Inconclusive terminal:** only certified special cases without a matched
    witness; this is below floor, not a survivor.
23. **Closest ML theorem:** Jarvis et al. fixed/copied-gate dynamics; Luo et al.
    weighted exposure; Koloskova et al. arbitrary order.
24. **Closest math theorem:** incremental-map commutators and bounded hybrid
    reachability.
25. **Strongest Reviewer-2 attack:** the decomposition is a tautological add-and-
    subtract identity and the witness is merely a switched-system branch change.
26. **Paper story:** genuine feature-learning order effects would be exactly the
    part not determined by fixed-cell noncommutativity.
27. **Kill condition:** no matched-standard witness, or all conclusions follow
    from branch-map algebra without a new ML consequence.

## F2 — Activation-access reachability boundary

1. **Exact research question:** Can a finite, noncircular access object computed
   from data, initialization region, update rule and prefix characterize whether
   a curriculum can revive neurons and reach a lower-risk representation?
2. **Candidate Main Theorem:** `ASPIRATIONAL / UNPROVED`—a prefix-defined
   semialgebraic activation-access certificate gives a sharp necessary/sufficient
   boundary for reaching a specified zero-loss representation basin from a
   positive-measure initialization region, with a distinct unreachable lower-
   risk gap on the negative side.
3. **Quantifiers:** all datasets and rational steps in a declared class; every
   curriculum word of bounded length; every full-dimensional rational
   initialization box; existence/universality over neurons and states stated in
   the certificate, not hidden in prose.
4. **Theorem type:** sharp reachability characterization.
5. **Source-native motivation:** dead biased ReLUs, activation observers,
   dormant features and finite curricula are verified ML objects.
6. **Existing explanation:** inactive gates give zero hidden gradients; hybrid
   systems propagate reachable sets through guards.
7. **Proposed controlling object:** recursively represented reachable
   semialgebraic cells plus a productive-access label derived from the native
   gradient map—not from observed terminal success.
8. **Natural witness:** a rational full-dimensional box containing both
   revival-capable and permanently dead subcells under two same-multiset orders.
9. **Minimal legal instance:** $d=1,m=1,n=2$ with nonzero bias; $m=2$ must be
   tested for residual coupling and functional equivalence.
10. **Parameter boundaries:** dead/alive/equality guards, positive-measure boxes,
    one/two epochs, trainable output layer and LR crossing thresholds.
11. **Bridge B1:** a finite symbolic access certificate that is not a trajectory
    oracle.
12. **Bridge B2:** access-to-terminal-risk/representation theorem.
13. **Dependency graph:** exact guarded maps -> set propagation -> access
    certificate -> basin reachability -> loss/representation boundary.
14. **Standard-reduction candidate:** piecewise-polynomial hybrid reachability,
    graph reachability, mixed-integer feasibility and active-set methods.
15. **Exact reduction map:** nodes are activation cells at each prefix; edges are
    nonempty semialgebraic images under the prescribed sample map.
16. **Where reduction fails:** only if an ML-specific low-dimensional certificate
    compresses these sets while sharply controlling terminal function.
17. **ML-specific witness:** matched generic reachability graph/access signature
    but different terminal function, resolved by the proposed native label.
18. **Proof probe:** propagate minimal exact cells and test necessity,
    sufficiency, revival, output-layer coupling and positive measure.
19. **Falsifier:** same access object with different terminal risk; different
    access object with the same function; or a required second optimization
    theorem.
20. **Positive certificate:** quantified box inequalities and exact terminal-risk
    separation not obtainable by BFS alone.
21. **Negative certificate:** exact counterexample to necessity/sufficiency or a
    complete reduction to generic hybrid reachability.
22. **Inconclusive terminal:** finite sampled trajectories without a box proof;
    labeled heuristic and below floor.
23. **Closest ML theorem:** Tian's observer/specialization theorem, Vardi et al.
    dead regions, AGF dormant-feature utility.
24. **Closest math theorem:** Bazille et al. bounded piecewise-affine reachability
    and semialgebraic set propagation.
25. **Strongest Reviewer-2 attack:** “access” either encodes the full future
    reach set (circular/intractable) or is too coarse to imply optimization.
26. **Paper story:** a finite activation state, rather than static loss/Hessian,
    would determine which representations a curriculum can reach.
27. **Kill condition:** circular definition, generic reachability substitution,
    failed necessity/sufficiency, or a second independent basin theorem.

## F3 — Width/symmetry curriculum boundary

1. **Exact research question:** How do curriculum order and natural
   initialization diversity jointly contract or amplify deviations from the
   identical-neuron manifold, and can that yield a sharp function-level width
   boundary?
2. **Candidate Main Theorem:** `ASPIRATIONAL / UNPROVED`—the ordered transverse
   monodromy along the symmetric training trajectory supplies a coupled
   contraction/expansion threshold; under a natural exchangeable continuous
   initialization, this threshold and width determine the probability of
   functionally distinct specialization versus symmetric high risk.
3. **Quantifiers:** widths $m\ge2$ (probes $m=2,3$), exchangeable absolutely
   continuous initializations that do not delete neighborhoods of the diagonal,
   same-multiset curricula, explicit finite/infinite horizon, and function-level
   good/bad events invariant to permutations.
4. **Theorem type:** matching boundary with positive and negative regimes.
5. **Source-native motivation:** population symmetry breaking, student
   specialization, width-induced saddle changes and jointly trained layers are
   verified phenomena.
6. **Existing explanation:** exact permutation invariance preserves the diagonal;
   random starts almost surely leave it; width increases sign/feature coverage.
7. **Proposed controlling object:** the curriculum-ordered transverse Jacobian
   product along the symmetric base trajectory, paired with activation-access
   margins.
8. **Natural witness:** exchangeable continuous perturbations around a symmetric
   center; no assigned neuron and no conditioned favorable signs.
9. **Minimal legal instance:** $d=1,m=2,n=2$ for the transverse block; $m=3$ and
   $d=2$ must test whether width contributes beyond repeated copies.
10. **Parameter boundaries:** exact/near symmetry, zero/nonzero bias, gate
    equality, one/two epochs, LR spectral-radius crossings.
11. **Bridge B1:** exact transverse variational dynamics and a certified nonlinear
    remainder on a near-diagonal tube.
12. **Bridge B2:** transverse separation to terminal function/risk probability.
13. **Dependency graph:** symmetry invariance -> transverse monodromy -> tube
    contraction/expansion -> activation divergence -> function event -> width
    probability.
14. **Standard-reduction candidate:** equivariant dynamical systems, products of
    Jacobians, binomial sign coverage and coupon collector.
15. **Exact reduction map:** the $S_m$ standard representation carries $m-1$
    identical transverse blocks obtained by linearizing one sample update on the
    diagonal.
16. **Where reduction fails:** only if curriculum-dependent gate access couples
    these blocks nonlinearly to distinct terminal functions and yields a boundary
    not expressible by independent initial coverage.
17. **ML-specific witness:** matched initial diversity law and static Hessian but
    two curricula produce opposite transverse stability and different functions.
18. **Proof probe:** prove diagonal invariance, derive exact per-sample transverse
    matrices, compose two orders, and audit near-symmetry and width-three cases.
19. **Falsifier:** continuous initialization makes the exact bad set null and all
    remaining width dependence is binomial, or monodromy changes only parameter
    labels/finite-time scale.
20. **Positive certificate:** exact order-dependent spectral boundary plus an
    open near-diagonal function-level separation and non-binomial width law.
21. **Negative certificate:** standard transverse-stability reduction, repeated
    width blocks, or failure to connect to terminal function.
22. **Inconclusive terminal:** finite-time amplification without a certified
    function/basin consequence; below paper floor.
23. **Closest ML theorem:** Tian spontaneous symmetry breaking; Tinaz et al.
    width/sign dynamics; Arjevani--Field width-induced symmetry changes.
24. **Closest math theorem:** invariant fixed spaces, transverse monodromy and
    equivariant bifurcation.
25. **Strongest Reviewer-2 attack:** this is standard linear stability around a
    measure-zero manifold plus an independent small-ball probability.
26. **Paper story:** curriculum would alter representation only when it changes
    the transverse stability of natural near-symmetric neuron populations.
27. **Kill condition:** independent coupon-collector probability, standard
    monodromy with no ML-specific witness, or a second unrelated basin theorem.

