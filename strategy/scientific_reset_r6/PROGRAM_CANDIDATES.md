# SCIENTIFIC-RESET-R6 Frozen Program Candidates

**Simultaneous freeze time:** `2026-08-12T12:50:58.9108505+08:00`  
**Status:** six generated, one per frozen stratum; no replacement generation is permitted.  
Every Main Theorem below is **ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED**.

## R6-P01 — Genealogically correlated verifier errors in adaptive reasoning search

1. **ID:** `R6-P01`.
2. **Phenomenon stratum:** S1, search-policy feedback in inference scaling.
3. **Source-verified ML phenomenon:** verifier-guided search can lose its advantage as budget increases, while adaptive branching changes the width/depth allocation using external feedback.
4. **Why ICLR cares:** inference-time compute is a principal performance axis, and marginal verifier accuracy does not tell practitioners when added search will help.
5. **Native mathematical model:** a depth-`H`, branching-`m` reasoning tree; node validity propagates through parents, and a score is corrupted by a parent-shared Bernoulli shock plus node-specific noise.
6. **Learner/algorithm:** an adaptive policy choosing `GENERATE`, `REFINE`, or `STOP` from the scored partial tree under node budget `B`.
7. **Information/access model:** the policy sees prompts, generated text genealogy, verifier scores and consumed budget; it does not see node validity or shock labels.
8. **Observable outcome:** probability of returning a valid terminal answer and the budget at which adaptive search falls below repeated sampling.
9. **Assumptions:** finite `H,m,B`; a stated validity-transition kernel; verifier marginal accuracy `a>1/2`; shared-error parameter `rho`; no independence across siblings unless `rho=0`.
10. **Candidate Main Theorem:** characterize the minimax success curve and a sharp `rho`--budget transition for adaptive search versus repeated sampling, including a matched-marginal lower pair and an allocation rule above the identifiable regime.
11. **Exact quantifiers:** for every fixed `H,m`, every `a in (1/2,1)`, all `B`, and all shared-shock models in the frozen family, upper/lower success bounds match up to a universal factor; at `rho=0` success grows with effective leaf count, while for `rho>=rho_c(H,m,a,B)` a genealogy-wide error floor controls.
12. **Theorem type:** native adaptive phase transition plus matching positive/negative result.
13. **Existing explanation X:** more samples and a more accurate verifier improve selection.
14. **Proposed result Y:** identical verifier marginal accuracy can yield opposite budget scaling because ancestry concentrates errors.
15. **Controlling mechanism Z:** the mass of verifier error shared by the smallest ancestor cut separating valid leaves.
16. **Why surprising:** extra adaptive search can amplify rather than average verifier error even when every score has the same calibrated marginal.
17. **Natural witness:** two verifier channels with the same per-node confusion matrix: independent node noise versus one root-shared shock.
18. **Closest ML works:** AB-MCTS; Scaling Flaws; ETS.
19. **Closest mathematical works:** correlated branching processes, Bayesian tree search, progressive widening, and correlated multiple testing.
20. **Exact difference:** the candidate seeks a minimax theorem for endogenous genealogy and matched verifier marginals, not an empirical search comparison.
21. **Historical distinction:** it does not reopen historical independent best-of-N/order-statistics objects; dependence is carried by the generated tree.
22. **Minimal legal instance:** depth two, binary branching, one valid child per valid parent, budget four, and a binary verifier.
23. **Parameter boundaries:** `a=1/2` uninformative; `rho=0` independent baseline; `rho=1` common shock; fixed finite `H`; no hidden correctness oracle.
24. **Bridge B1:** derive a success recursion for an adaptive policy under shared genealogical error.
25. **Bridge B2 or NONE:** convert the recursion into a minimax allocation boundary against repeated sampling.
26. **Bridge coupling:** both use the same ancestor-cut error variable.
27. **Dependency graph:** matched channel family -> adaptive recursion -> upper/lower cut bound -> allocation comparison.
28. **Primary proof route:** condition on shared shocks, use a dynamic program on posterior tree states, then optimize the leaf/refinement split.
29. **Adversarial falsifier:** show that belief-state augmentation turns the model into an ordinary finite-horizon POMDP/controlled branching process with an existing optimality recursion.
30. **Positive certificate:** a cut-dependent term that cannot be expressed through standard belief state plus transition kernel and gives matching bounds.
31. **Negative certificate:** an exact reduction of every native variable and conclusion to a controlled branching/POMDP theorem.
32. **Inconclusive condition:** a numerical phase curve without matching bounds.
33. **CPU/symbolic validation:** exact enumeration of depth-two rational channels and all deterministic policies, only if the reduction audit survives.
34. **Standard-reduction candidate A:** controlled branching process / finite-horizon POMDP.
35. **Standard-reduction candidate B:** correlated multiple testing with family shocks.
36. **Attempted reduction map:** node text/history -> belief state; generator -> controlled transition; score -> observation kernel; `GENERATE/REFINE` -> action; valid-leaf output -> terminal reward.
37. **Where the reduction fails:** only if the learned generator changes its transition law through the full textual genealogy in a way not captured by a finite belief kernel; that feature is absent from the frozen model.
38. **ML-specific nonreducibility witness:** independent and root-shared verifier channels match marginal accuracy but yield different native search behavior.
39. **Proof obligation for that witness:** compute both depth-two optimal policies and show the gap persists after matching validity marginals and total score counts.
40. **Strongest Reviewer-2 attack:** the witness demonstrates correlation matters, but controlled branching already says exactly that.
41. **Kill condition:** full R-D reduction or no theorem-level residue after the belief-state map.
42. **Complete-paper story:** a sharp budget/error boundary plus an adaptive rule and a matching adverse channel; it fails if the boundary is merely a standard controlled-branching application.

## R6-P02 — Query-closure requirements for reusable KV caches

1. **ID:** `R6-P02`.
2. **Phenomenon stratum:** S2, query-dependent KV-cache retention.
3. **Source-verified ML phenomenon:** query-aware compression can rank methods differently from compress-once/query-agnostic reuse, and long generation exposes tokens not important at prefill time.
4. **Why ICLR cares:** long-context deployment depends on whether one compressed cache can answer future queries, not only on a query-appended benchmark.
5. **Native mathematical model:** a hard-attention transformer layer stores key/value pointer tokens; starting from query `q`, `h` autoregressive retrieval steps follow a pointer map through the retained cache.
6. **Learner/algorithm:** one-shot retention of at most `b` tokens, either before seeing `q` or after seeing `q`; decoder performs exact hard retrieval.
7. **Information/access model:** full prompt keys/values are visible at compression; the future query is either visible or unavailable; an evicted token cannot be restored.
8. **Observable outcome:** exact answer recovery after `h` retrieval steps.
9. **Assumptions:** unique keys; deterministic pointers; hard attention with a fixed tie rule; `b<N`; no external document oracle after compression.
10. **Candidate Main Theorem:** query-aware success is equivalent to retaining the query-induced closure, whereas any query-agnostic reusable cache below a sharp budget fails on a matched family; extend the boundary to head-partitioned caches.
11. **Exact quantifiers:** for every pointer document of size `N`, query `q`, horizon `h` and budget `b`, the visible-query decoder succeeds iff the retained set contains its length-`h` closure; for every agnostic rule with `b<N`, there exists a query with a missing required pointer.
12. **Theorem type:** necessity--sufficiency plus an access-specific lower boundary.
13. **Existing explanation X:** retain tokens with large prefill attention or retrieval-head salience.
14. **Proposed result Y:** sufficient memory depends on a recursively revealed query closure, not a query-independent token score.
15. **Controlling mechanism Z:** cardinality and head placement of the query-induced pointer closure.
16. **Why surprising:** two caches with identical size and prefill salience histograms can have success one and zero.
17. **Natural witness:** two query locations over the same document make disjoint pointer chains relevant.
18. **Closest ML works:** SnapKV, HeadKV, RazorAttention, RefreshKV, and the 2026 query-visibility audit.
19. **Closest mathematical works:** graph reachability, paging, pointer chasing, indexing and streaming lower bounds.
20. **Exact difference:** the proposed statement names transformer head/cache access and an autoregressive retrieval closure.
21. **Historical distinction:** it is not a hidden-label or positional-aliasing object; keys are unique and the access difference is explicit.
22. **Minimal legal instance:** four key/value tokens, two disjoint length-two chains, one query, and cache budget two.
23. **Parameter boundaries:** visible versus hidden query; `b`; `N`; horizon `h`; number of heads; no refresh access.
24. **Bridge B1:** exact hard-attention closure lemma.
25. **Bridge B2 or NONE:** head-partitioned lift with a common global budget.
26. **Bridge coupling:** the lift sums per-head closures.
27. **Dependency graph:** pointer semantics -> closure lemma -> matched-cache lower pair -> head-budget characterization.
28. **Primary proof route:** induction over decoding steps and an adversarial query chosen outside the retained set.
29. **Adversarial falsifier:** exhibit an invertible reduction to reachability/pointer chasing that preserves input, cache, query timing and error exactly.
30. **Positive certificate:** a soft-attention/head-interaction term that changes the closure boundary while the pointer transcript is fixed.
31. **Negative certificate:** exact equality with graph reachability plus an indexing/pointer-chasing lower bound.
32. **Inconclusive condition:** an empirical cache ranking without a certified query family.
33. **CPU/symbolic validation:** exhaustive finite pointer documents only if the standard reduction is not exact.
34. **Standard-reduction candidate A:** graph reachability/paging.
35. **Standard-reduction candidate B:** one-way indexing/pointer chasing.
36. **Attempted reduction map:** tokens -> vertices; values -> successor edges; query -> start vertex; retained KV slots -> stored vertices; decoder success -> path availability.
37. **Where the reduction fails:** it does not fail for the frozen hard-attention model; the transformer computation disappears completely.
38. **ML-specific nonreducibility witness:** same memory size and prefill salience, different query-specific closures yield different decoding.
39. **Proof obligation for that witness:** certify matched salience and exact chain recovery/failure independently.
40. **Strongest Reviewer-2 attack:** the 2026 audit already supplies the ML phenomenon and the theorem is textbook pointer chasing.
41. **Kill condition:** exact R-E/reachability map or direct empirical collision leaving no transformer-specific theorem.
42. **Complete-paper story:** query-aware sufficiency and reusable-cache impossibility with a constructive head allocation; it collapses if hard attention is only a wrapper around pointer chasing.

## R6-P03 — State congruence for transformer computation reuse

1. **ID:** `R6-P03`.
2. **Phenomenon stratum:** S3, learned state reuse and compositional generation.
3. **Source-verified ML phenomenon:** transformers can extrapolate state tracking under certain algebraic structures, yet composition remains sample inefficient and brittle.
4. **Why ICLR cares:** reasoning systems must reuse learned computation at lengths and compositions not present in training.
5. **Native mathematical model:** a weight-tied transformer block implements transitions over a finite latent state set; a decoder reads a task label after an arbitrary transition word.
6. **Learner/algorithm:** gradient-trained transformer followed by recurrent application of the learned block.
7. **Information/access model:** short transition traces and labels are observed; the latent state presentation and longer compositions are not.
8. **Observable outcome:** exact length extrapolation for all transition words up to arbitrary length.
9. **Assumptions:** finite state set and alphabet; deterministic transitions; bounded-width attention; exact training fit on all words of length at most `L`.
10. **Candidate Main Theorem:** extrapolation holds iff the learned representation induces a decoder-compatible transition congruence refining the task's minimal state quotient, with a matching indistinguishable-short-trace failure family.
11. **Exact quantifiers:** for every finite transition system and every learned block fitting all traces of length `<=L`, characterize when all longer words are decoded correctly; construct two systems agreeing on the observed ball but diverging beyond it when congruence fails.
12. **Theorem type:** sharp characterization and structural lower family.
13. **Existing explanation X:** sufficient depth, attention concentration, or simple algebraic action enables extrapolation.
14. **Proposed result Y:** correctness is controlled by compatibility of the learned state quotient with composition and decoding.
15. **Controlling mechanism Z:** a transformer-induced transition congruence.
16. **Why surprising:** identical local transition spectra and training error may coexist with opposite unbounded reuse.
17. **Natural witness:** two presentations of the same local transition graph with decoder labels placed on different unresolved equivalence classes.
18. **Closest ML works:** the ICLR 2025 formal framework, the NeurIPS 2025 CoT group-action theorem, composition limits, and induction-head bridge work.
19. **Closest mathematical works:** Myhill--Nerode congruence, semigroup actions, finite automata identification and circuit complexity.
20. **Exact difference:** the intended controller is extracted from learned transformer representations, not given as a symbolic automaton.
21. **Historical distinction:** positions are unique and unbounded; no positional-aliasing or softmax-dilution mechanism is used.
22. **Minimal legal instance:** four states, two transition symbols, a two-layer tied block and traces of length two.
23. **Parameter boundaries:** state count; alphabet size; training radius `L`; width/depth; representation tolerance is zero in the population target.
24. **Bridge B1:** prove learned attention realizes a well-defined state quotient from finite traces.
25. **Bridge B2 or NONE:** prove quotient compatibility is necessary and sufficient for arbitrary composition.
26. **Bridge coupling:** the learned quotient is the shared object.
27. **Dependency graph:** training interpolation -> representation quotient -> semigroup compatibility -> length extrapolation.
28. **Primary proof route:** extract equivalence classes from hidden states, then apply composition induction and construct a short-trace indistinguishability pair.
29. **Adversarial falsifier:** show B2 is exactly Myhill--Nerode and B1 requires a separate representation/optimization theorem.
30. **Positive certificate:** a transformer-specific mechanism forcing the quotient from gradient training with no extra bridge.
31. **Negative certificate:** decomposition into an automata theorem plus an independent learned-representation theorem.
32. **Inconclusive condition:** a hand-programmed transformer that realizes the quotient.
33. **CPU/symbolic validation:** finite transition-system enumeration cannot certify the gradient-learning bridge.
34. **Standard-reduction candidate A:** Myhill--Nerode/semigroup characterization.
35. **Standard-reduction candidate B:** finite-system identifiability or circuit learnability.
36. **Attempted reduction map:** hidden-state equality -> automaton equivalence; tied block -> transition action; decoder -> accepting/output partition; arbitrary prompts -> words.
37. **Where the reduction fails:** only at proving that training selects the required quotient; that is an independent optimization/representation breakthrough.
38. **ML-specific nonreducibility witness:** equal local transition matrices/spectra and training traces but different decoder-aligned learned quotients.
39. **Proof obligation for that witness:** produce both via the same training algorithm and initialization law, not hand-code the representations.
40. **Strongest Reviewer-2 attack:** the characterization is automata theory, while making it learned requires a separate theorem already close to recent work.
41. **Kill condition:** B1 and B2 are two uncoupled breakthroughs or current group-action/identifiability theorems directly cover the target.
42. **Complete-paper story:** learned quotient extraction, necessity/sufficiency and a failure pair; it is invalid as one Program if representation selection is independent of the congruence theorem.

## R6-P04 — Activation-access boundaries for block curricula in ReLU feature learning

1. **ID:** `R6-P04`.
2. **Phenomenon stratum:** S4, nonlinear feature formation under data order or mixture shift.
3. **Source-verified ML phenomenon:** curriculum direction changes learning dynamics; small-initialization networks activate features sequentially; LR schedules alter the effective value of late data.
4. **Why ICLR cares:** single-pass pretraining makes order a design variable, but fixed-feature weighting cannot explain when examples create access to previously inactive features.
5. **Native mathematical model:** finite-width two-layer ReLU regression trained by one-pass SGD on orthogonal signed data clusters presented in blocks.
6. **Learner/algorithm:** SGD with fixed step `eta`, fixed initialization and no replay; order is the only changed algorithm input.
7. **Information/access model:** training examples, schedule and current parameters are available; future gradients from inactive ReLU regions are zero and no data is revisited.
8. **Observable outcome:** which feature cones ever activate and the final population/empirical risk after one pass.
9. **Assumptions:** squared loss; finite width; separated feature cones; strict margins avoid the ReLU derivative at zero; identical example multiset across schedules.
10. **Candidate Main Theorem:** characterize successful block curricula by reachability in an endogenous activation-access graph; prove a necessity/sufficiency boundary and a matched-static-surrogate order pair with constant risk separation.
11. **Exact quantifiers:** for all cluster counts `k`, widths `r>=k`, separated directions and target amplitudes in stated margin intervals, every block schedule respecting the activation partial order learns all clusters within an explicit error, while any schedule violating a required edge has a constructed constant residual; the two-cluster scalar restriction is exact.
12. **Theorem type:** path-dependent mechanism theorem with matching positive/negative regimes.
13. **Existing explanation X:** a curriculum reweights examples through learning-rate mass or reduces gradient noise.
14. **Proposed result Y:** order can create or destroy the parameter region in which a later feature has a nonzero gradient, even with identical static risk, Hessian and LR multiset.
15. **Controlling mechanism Z:** reachability of feature cones in the schedule-dependent activation-access graph.
16. **Why surprising:** a later example can be informationally present yet algorithmically invisible until an earlier block flips a ReLU gate.
17. **Natural witness:** the same two signed examples in `A then B` versus `B then A`, with `B` inactive at initialization and activated only after `A` crosses the weight sign.
18. **Closest ML works:** AGF; Early Alignment; 2026 LLM-curriculum dynamics; curriculum/LR incompatibility.
19. **Closest mathematical works:** piecewise-affine hybrid systems, active-set methods, singular perturbation and switched gradient dynamics.
20. **Exact difference:** static weighted exposure and Hessian are identical, but the schedule changes which data generate gradients through endogenous nonlinear gates.
21. **Historical distinction:** the main object is neither a fixed-feature quadratic product nor the closed affine self-correction recursion; its switch is a learned ReLU activation.
22. **Minimal legal instance:** one scalar ReLU `f_w(x)=max(0,wx)`, examples `A=(1,-c)` and `B=(-1,1)`, `w0>0`, `0<eta<1`.
23. **Parameter boundaries:** strict crossing `(1-eta)^m(w0+c)<c`; no equality at zero; `c>0`; block sizes `m,n>=1`; cone separation for the lift.
24. **Bridge B1:** exact two-cluster gate-crossing and loss-ratio characterization.
25. **Bridge B2 or NONE:** lift the activation-access graph to `k` separated cones and finite width.
26. **Bridge coupling:** every lifted edge is the same gate-crossing event proved in B1.
27. **Dependency graph:** exact scalar crossing -> matched-static witness -> cone edge lemma -> graph reachability -> schedule upper/lower boundary.
28. **Primary proof route:** solve the piecewise recurrences, establish robust margins, then induct on a topological order of feature cones.
29. **Adversarial falsifier:** show the scalar result is routine switching algebra and construct a multi-neuron schedule whose interactions violate edge-wise composition.
30. **Positive certificate:** a robust edge-composition lemma yielding the frozen graph characterization without another representation theorem.
31. **Negative certificate:** exact scalar witness plus failure of edge composition, showing the probe is only a toy active-set calculation.
32. **Inconclusive condition:** numerical order sensitivity with no certified crossing margins.
33. **CPU/symbolic validation:** exact rational recurrence checks and boundary tests after analytic derivation.
34. **Standard-reduction candidate A:** switched/piecewise-affine dynamical system.
35. **Standard-reduction candidate B:** fixed-feature implicit sample reweighting.
36. **Attempted reduction map:** parameter -> hybrid state; ReLU sign pattern -> mode; example type -> switching map; schedule -> word in affine maps; risk -> terminal cost.
37. **Where the reduction fails:** fixed-feature weighting cannot represent zero-to-nonzero gradient access; hybrid dynamics fully represents B1 but does not automatically give a field-level multi-feature graph theorem.
38. **ML-specific nonreducibility witness:** the two schedules have identical dataset, empirical/static risk, initialization Hessian and step-size multiset, but different final B-task loss because `A` creates the `B` feature gradient only in one order.
39. **Proof obligation for that witness:** derive exact maps, crossing condition and loss ratio, and certify every matched surrogate.
40. **Strongest Reviewer-2 attack:** B1 is a one-dimensional active-set recurrence; B2 may be a separate and much harder interaction theorem.
41. **Kill condition:** B1 is standard and B2 lacks a direct robust composition lemma, or current AGF/early-alignment theory already supplies the graph result.
42. **Complete-paper story:** an observable schedule partial order, sharp success/failure boundary, exact matched-surrogate witness, and a curriculum design consequence; the story fails if only the scalar witness survives.

## R6-P05 — Order-sensitive conditioning feedback in guided generation

1. **ID:** `R6-P05`.
2. **Phenomenon stratum:** S5, conditioning feedback in generative dynamics.
3. **Source-verified ML phenomenon:** guidance effects depend on noise regime and current trajectory; feedback and higher-order/structured guidance already improve fixed CFG.
4. **Why ICLR cares:** guidance controls fidelity, diversity and rare modes in deployed generative models.
5. **Native mathematical model:** a probability-flow ODE with unconditional vector field `u_t`, two condition residuals `g_t^1,g_t^2`, and state-dependent feedback gains.
6. **Learner/algorithm:** a guided sampler applying two condition operators in alternating finite intervals.
7. **Information/access model:** pretrained conditional/unconditional score evaluations and current latent state; true density and future path are unavailable.
8. **Observable outcome:** terminal rare-mode mass and prompt-condition satisfaction.
9. **Assumptions:** smooth bounded vector fields, exact ODE integration in the population target, stated mixture model for rare modes.
10. **Candidate Main Theorem:** characterize when condition order is immaterial and when a bracket-like feedback term creates a sharp rare-mode distortion despite equal integrated guidance magnitude.
11. **Exact quantifiers:** for all two-condition vector fields in a bounded smoothness class and all small interval sizes, vanishing native commutator is sufficient for order equivalence; a matched family with nonzero commutator has terminal mass separation of the leading certified order.
12. **Theorem type:** native noncommutative phase/boundary result.
13. **Existing explanation X:** guidance scale and score error determine fidelity/diversity.
14. **Proposed result Y:** the temporal order of conditioning feedback changes the generated law even when total guidance energy and local spectra match.
15. **Controlling mechanism Z:** a state-weighted Lie bracket between conditional feedback fields.
16. **Why surprising:** identical condition strength summaries can produce opposite rare-mode outcomes.
17. **Natural witness:** two smooth condition fields with matched norms/Jacobians but reversed application order.
18. **Closest ML works:** Inner CFG, training-free loss guidance, Feedback Guidance, CFG mechanism analysis.
19. **Closest mathematical works:** noncommutative ODE splitting, Baker--Campbell--Hausdorff expansion, feedback control and Fokker--Planck transport.
20. **Exact difference:** the intended conclusion concerns the terminal generated law and rare-mode mass under learned condition fields.
21. **Historical distinction:** it does not reuse DSSI/mixture-weight score sensitivity or a global score-error bound.
22. **Minimal legal instance:** a two-dimensional two-mode Gaussian-mixture flow with two affine condition fields and two time intervals.
23. **Parameter boundaries:** interval `delta`; feedback gain; mode separation; smoothness; exact scores in the base target.
24. **Bridge B1:** noncommutative local flow expansion with a terminal density functional.
25. **Bridge B2 or NONE:** transfer the local bracket sign to rare-mode mass over the full guided path.
26. **Bridge coupling:** both use the same transported bracket.
27. **Dependency graph:** field order -> bracket -> density perturbation -> rare-mode mass.
28. **Primary proof route:** BCH/variation-of-constants followed by continuity of the pushforward density.
29. **Adversarial falsifier:** show the entire result is standard operator splitting/feedback control, with CFG names substituted.
30. **Positive certificate:** an ML-specific condition-score identity that changes or nullifies the standard bracket law.
31. **Negative certificate:** exact standard ODE reduction or direct coverage by state-feedback guidance.
32. **Inconclusive condition:** visual sample differences or floating-point trajectory gaps.
33. **CPU/symbolic validation:** symbolic affine-flow composition only if the reduction audit leaves a residue.
34. **Standard-reduction candidate A:** BCH/operator splitting.
35. **Standard-reduction candidate B:** nonlinear feedback control and transport PDE.
36. **Attempted reduction map:** latent -> ODE state; conditional residual -> control vector field; guidance order -> splitting order; generated distribution -> pushforward measure.
37. **Where the reduction fails:** no concrete failure is present in the frozen smooth-vector-field model; learned scores only instantiate the fields.
38. **ML-specific nonreducibility witness:** equal integrated guidance norms and local Jacobian spectra, reversed native condition order, distinct terminal mass.
39. **Proof obligation for that witness:** prove equality of summaries and compute the pushforward mass difference exactly.
40. **Strongest Reviewer-2 attack:** this is a Lie-bracket calculation, while Feedback Guidance already owns the state-dependent ML story.
41. **Kill condition:** R-F standard corollary or current work directly covers conditioning feedback.
42. **Complete-paper story:** necessity/sufficiency for order invariance plus a rare-mode boundary and sampler principle; it collapses if the bracket is the whole theorem.

## R6-P06 — Activation-overlap obstructions to composing adapters

1. **ID:** `R6-P06`.
2. **Phenomenon stratum:** S6, discrete module composition under activation-dependent interference.
3. **Source-verified ML phenomenon:** input-dependent routing and neuron-aware merging outperform static similarity or parameter arithmetic, and task-vector/Jacobian overlap predicts interference in linearized regimes.
4. **Why ICLR cares:** foundation-model reuse increasingly composes many task modules without retraining the backbone.
5. **Native mathematical model:** a frozen one-hidden-layer ReLU backbone with rank-one adapters and a discrete top-`s` router; tasks induce input-dependent activation sets.
6. **Learner/algorithm:** select or sum pretrained adapters according to a router learned from a small memory.
7. **Information/access model:** backbone, adapters, router memory and unlabeled test inputs are available; future task identity and full retraining are unavailable.
8. **Observable outcome:** excess multi-task loss of the composed model relative to individual adapters.
9. **Assumptions:** finite task set; bounded inputs/weights; exact task adapters; deterministic tie-breaking; no oracle task label.
10. **Candidate Main Theorem:** characterize safe composition by an activation-overlap hypergraph and give a matched Gram/Jacobian-spectrum pair with opposite interference, plus a routing upper bound when the hypergraph is colorable.
11. **Exact quantifiers:** for all task collections in the frozen ReLU-adapter class, hypergraph separation implies zero or bounded cross-task interference; for every violation size there is a matched linear-surrogate family with constant excess loss.
12. **Theorem type:** discrete composition characterization with positive/negative regimes.
13. **Existing explanation X:** task-vector orthogonality or small tau-Jacobian product prevents interference.
14. **Proposed result Y:** nonlinear coactivation patterns, not global parameter overlap, determine whether modules can be safely selected or summed.
15. **Controlling mechanism Z:** input-conditioned activation-overlap hypergraph.
16. **Why surprising:** adapters with the same parameter Grams and Jacobian singular values can behave differently after discrete routing.
17. **Natural witness:** rotate two rank-one adapters within a symmetry of the global Gram while changing which ReLU cells coactivate on task inputs.
18. **Closest ML works:** L2R, NeuroMerging, tau-Jp task arithmetic and modular hyperteacher identification.
19. **Closest mathematical works:** hypergraph coloring, subspace packing, NTK linearization, mixture-of-experts gating and factor identifiability.
20. **Exact difference:** the candidate seeks a uniform loss theorem for discrete input-dependent activation cells, not a correlation metric.
21. **Historical distinction:** it does not reopen pMoE proper routing or matrix-factorization balance scope; modules and native access differ.
22. **Minimal legal instance:** two tasks, two rank-one adapters, two ReLU units and four inputs.
23. **Parameter boundaries:** adapter norm; activation margin; router memory; top-`s`; number of tasks; no hidden task label.
24. **Bridge B1:** prove matched linear surrogates can conceal activation-overlap interference.
25. **Bridge B2 or NONE:** convert hypergraph separation/coloring into a router with a loss guarantee.
26. **Bridge coupling:** the witness edges are precisely the conflicts the coloring must avoid.
27. **Dependency graph:** activation cells -> conflict hypergraph -> matched-surrogate lower pair -> routing/coloring upper bound.
28. **Primary proof route:** cell-wise ReLU expansion, construct an isospectral rotation pair, then color conflict edges and bound router errors.
29. **Adversarial falsifier:** show the hypergraph is just a discretized Jacobian support graph and the upper bound is standard gating/classification.
30. **Positive certificate:** an exact isospectral/isogram pair with distinct interference and a uniform cell-wise characterization.
31. **Negative certificate:** equivalence to tau-Jp/subspace overlap or a third independent task-identification requirement.
32. **Inconclusive condition:** a measured activation correlation on one model.
33. **CPU/symbolic validation:** enumerate the two-unit cells only if direct literature collision does not kill the Program.
34. **Standard-reduction candidate A:** Jacobian/subspace orthogonality.
35. **Standard-reduction candidate B:** mixture-of-experts gating/hypergraph coloring.
36. **Attempted reduction map:** adapter perturbation -> task vector; cell Jacobian -> feature subspace; overlap edge -> nonzero cross-task product; router -> classifier/color assignment.
37. **Where the reduction fails:** a global Jacobian spectrum can miss which inputs activate each cell, but NeuroMerging already moves to neuron/activation subspaces and the routing theorem still needs task identification.
38. **ML-specific nonreducibility witness:** equal adapter Grams and global Jacobian spectra, different input-conditioned activation cells, different composition loss.
39. **Proof obligation for that witness:** construct the pair with the same task data/access and certify the loss difference and all matched surrogates.
40. **Strongest Reviewer-2 attack:** the empirical mechanism is directly occupied, while a complete theorem requires separate nonlinear-cell and router-identification breakthroughs.
41. **Kill condition:** direct mechanism collision, full subspace/gating reduction, or a third bridge for task identification.
42. **Complete-paper story:** nonlinear interference lower pair, activation-hypergraph characterization and a safe router; it is not viable if the router or field-level lift is independent of the witness.

## Simultaneous generation statement

All six cards were generated before any G0--G10 disposition was assigned. No card is a survivor merely by being present here, and no killed card may be replaced in R6.
