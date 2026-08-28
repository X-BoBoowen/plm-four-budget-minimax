# Phase 2R7 Raw Branch Pool

Six raw branches were considered under the frozen grammar. They are not Programs. Every target below is `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED`.

## G01-U — eluder-controlled central construction

1. **Branch ID:** `G01-U`.
2. **Parent gap:** `R7-G01`.
3. **Type:** positive/upper.
4. **Frozen source model:** exact `(0,0)` distributional equality for central realizability LU; worst-case dataset/state; arbitrary deletion set revealed; no tickets.
5. **Native input/access:** finite explicit `H,X`, initial labeled multiset, later deleted tuples, one central state.
6. **Unavailable information:** retained tuples after training, future deletion query, tickets, retraining oracle.
7. **Exact target quantity:** worst-case central bits `s_H(n)`.
8. **Exact quantifier string:** for every finite `H` with eluder dimension `e`, construct a source-valid exact scheme with `s_H(n) <= poly(e,log|X|,log n)`.
9. **Uniform versus pointwise:** uniform over classes through declared parameters.
10. **Aspirational theorem schema:** `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED` — finite eluder dimension suffices for poly-parameter exact central arbitrary-deletion state.
11. **Structural component:** a deletion-invertible canonical representation of the evolving version space.
12. **Positive component:** encode at learning time; subtract the revealed deletion constraints; decide whether the remaining version space is empty.
13. **Negative component:** a class violating the proposed representation would refute this route, not necessarily the target theorem.
14. **Matching/tightness target:** polynomially match Thm. 4.3's eluder necessity.
15. **ML consequence:** identify when distributed tickets are unnecessary.
16. **Why surprising:** static version-space compression and ticketed mergeability do not provide inverse updates.
17. **Closest exact theorem:** R7S-01 Thm. 4.3/4.5/Open Problem 1 and Thm. D.3.
18. **Exact residual difference:** missing exact central construction; no bounded-deletion or ticketed retreat.
19. **Central nonstandard bridge:** eluder dimension -> deletion-invertible version-space basis.
20. **Why remaining steps are standard/source-backed:** if the basis supports exact subtraction, encoding/decoding is routine; this premise is unverified.
21. **Representative parameterized family:** all finite concept–point incidence systems of eluder depth `e`, including non-laminar version-space lattices.
22. **Mechanism-preservation map:** preserves offline encoder, arbitrary batch deletion, worst-case bits, exact output law.
23. **Positive kernel-certificate type:** universal constructive inverse-update lemma.
24. **Negative kernel-certificate type:** explicit small-eluder incidence family where that lemma fails.
25. **Quantifier-compilation requirement:** extend from any proposed basis family to every finite class without a second representation theorem.
26. **Strongest counterexample route:** many deletion-distinguishable datasets sharing all bounded eluder traces.
27. **Assumptions:** finite binary class/domain only.
28. **Assumption-removal opportunity:** none needed; already at source baseline.
29. **Routine-composition risk:** high; a successful special basis may be a standard dynamic sketch.
30. **Collision risk:** medium; no direct result, but compression/communication ancestors are dense.
31. **Paper-floor risk:** high if only one class family is covered.
32. **Strongest Reviewer-2 sentence:** “The proposed kernel merely restates the entire open problem as an inverse-compression lemma.”
33. **Below-bar result:** a parity, threshold, bounded-deletion, or ticketed-only construction.
34. **Failure probability by component:** structural bridge very high; exact construction high; collision medium; paper floor high.
35. **Generation disposition:** `FAILED AT GENERATION — NONREPRESENTATIVE/ONE-SIDED KERNEL AND UNRESOLVED UNIVERSAL LIFT`.

## G01-L — small-eluder exponential central-memory separation

1. **Branch ID:** `G01-L`.
2. **Parent gap:** `R7-G01`.
3. **Type:** lower/separation.
4. **Frozen source model:** same exact central `(0,0)` realizability setting.
5. **Native input/access:** explicit finite incidence or linear-equation class, initial data, revealed deleted equations.
6. **Unavailable information:** remaining equations except through state/query; tickets.
7. **Exact target quantity:** central memory versus `e(H),log|X|,log n`.
8. **Exact quantifier string:** construct fixed classes `H_d` with `e(H_d),log|X_d|=poly(d)` and sizes `n_d=2^{Theta(d)}` such that every source-valid scheme uses `2^{Omega(d)}` worst-case bits.
9. **Uniform versus pointwise:** asymptotic class-family separation; each `H_d` is fixed before its dataset/query.
10. **Aspirational theorem schema:** `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED` — finite eluder and all listed classical dimensions do not suffice for polynomial central memory.
11. **Structural component:** deletion-sensitive linear-consistency/rank information survives in exponentially many independent coordinates.
12. **Positive component:** sought meaningful central-positive regime with the same dimensions and interface.
13. **Negative component:** one-way communication/fooling family forces exponential state.
14. **Matching/tightness target:** exponential separation, not one extra `Omega(e)` term.
15. **ML consequence:** exact central unlearning may require retaining dataset-scale information even for algebraically simple classes.
16. **Why surprising:** parity has compact static linear-algebra descriptions and eluder dimension `d`.
17. **Closest exact theorem:** R7S-01 parity version-space-compression lower `Omega(d^2)` and central eluder lower.
18. **Exact residual difference:** exponential-in-`d` central lower under arbitrary deletions, potentially negating Open Problem 1.
19. **Central nonstandard bridge:** encode an exponential one-way indexing problem into legal deletion queries for parity/linear constraints.
20. **Why remaining steps are standard/source-backed:** after a legal fooling family, communication counting is standard; verifying a positive regime is not source-backed.
21. **Representative parameterized family:** parity concepts over `F_2^d`; datasets are labeled linear equations with multiplicities; deletion queries remove known equations.
22. **Mechanism-preservation map:** query is a submultiset of Alice's dataset; encoder is offline; decoder sees exactly the deleted equations; exact consistency is the output.
23. **Positive kernel-certificate type:** an explicit `poly(d,log n)` exact summary for all parity datasets, which would refute the proposed separation.
24. **Negative kernel-certificate type:** a `2^{Omega(d)}`-bit one-way fooling/indexing reduction with independent legality and dimension certificates.
25. **Quantifier-compilation requirement:** lower must hold for all randomized `(0,0)` schemes, not only deterministic sketches; Yao/distribution equality must be handled.
26. **Strongest counterexample route:** canonical row-space/circuit summary may compress every legal query to polynomial size.
27. **Assumptions:** finite field parity class; exponentially many possible examples; arbitrary deletion size.
28. **Assumption-removal opportunity:** extend from parity to broader representable matroids only after the core lower.
29. **Routine-composition risk:** high with turnstile rank/one-way communication, though offline preprocessing prevents direct import.
30. **Collision risk:** medium-high.
31. **Paper-floor risk:** decisive lower could clear the floor, but the required same-interface positive regime is absent.
32. **Strongest Reviewer-2 sentence:** “This is either a streaming-rank lower bound in new notation or an isolated impossibility with no structural positive side.”
33. **Below-bar result:** polynomial `d^2` lower, deterministic-only lower, or a hard-coded answer table.
34. **Failure probability by component:** legal exponential encoding high; randomized lift medium-high; positive regime very high; collision medium-high.
35. **Generation disposition:** `FAILED AT GENERATION — MISSING MEANINGFUL POSITIVE REGIME / SECOND INDEPENDENT BREAKTHROUGH`.

## G01-C — deletion-response equivalence parameter

1. **Branch ID:** `G01-C`.
2. **Parent gap:** `R7-G01`.
3. **Type:** characterization.
4. **Frozen source model:** exact central `(0,0)` realizability setting.
5. **Native input/access:** incidence structure, dataset, deletion query.
6. **Unavailable information:** same as G01-U/L.
7. **Exact target quantity:** number/rank of equivalence classes of datasets having identical answers to all legal deletion queries.
8. **Exact quantifier string:** characterize minimum state by logarithm of the deletion-response table complexity.
9. **Uniform versus pointwise:** exact per-class/per-`n`.
10. **Aspirational theorem schema:** `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED` — response equivalence is necessary and sufficient for central bits.
11. **Structural component:** Myhill–Nerode/one-way communication equivalence classes.
12. **Positive component:** store equivalence-class identifier.
13. **Negative component:** distinguishable rows require distinct states.
14. **Matching/tightness target:** exact up to rounding/randomization.
15. **ML consequence:** nominally identifies retained information.
16. **Why surprising:** it would be exact, but tautological.
17. **Closest exact theorem:** deterministic one-way communication complexity/answer-table row counting.
18. **Exact residual difference:** terminology only.
19. **Central nonstandard bridge:** none; the target behavior is built into the definition.
20. **Why remaining steps are standard/source-backed:** both directions are immediate.
21. **Representative parameterized family:** arbitrary response matrices.
22. **Mechanism-preservation map:** formal but not explanatory.
23. **Positive kernel-certificate type:** row identifier.
24. **Negative kernel-certificate type:** distinct-row fooling set.
25. **Quantifier-compilation requirement:** randomized distributional equality would require an even more operational communication quantity.
26. **Strongest counterexample route:** two classes with same named parameter but different memory after randomization.
27. **Assumptions:** finite tables.
28. **Assumption-removal opportunity:** none.
29. **Routine-composition risk:** certain.
30. **Collision risk:** direct conceptual collision.
31. **Paper-floor risk:** fatal.
32. **Strongest Reviewer-2 sentence:** “The dimension is the logarithm of the answer table and therefore circular.”
33. **Below-bar result:** the entire proposed result.
34. **Failure probability by component:** non-circularity certain failure; novelty certain failure; paper floor certain failure.
35. **Generation disposition:** `FAILED AT GENERATION — CIRCULAR ANSWER-TABLE CHARACTERIZATION`.

## G02-U — adaptive all-finite-VC upper

1. **Branch ID:** `G02-U`.
2. **Parent gap:** `R7-G02`.
3. **Type:** positive/upper.
4. **Frozen source model:** full-feedback adaptive hidden-indicator protocol; unknown fixed marginal; expected combined error.
5. **Native input/access:** represented class, horizon, observed labeled history, learner randomness; information-theoretic version-space access declared.
6. **Unavailable information:** marginal/sampler, indicator, target, future/adversary randomness.
7. **Exact target quantity:** `sup E[MisErr+AbsErr]`.
8. **Exact quantifier string:** Uniform-VC statement from `QUANTIFIER_AUDIT.md`, with universal `c>0` and polynomial dependence on `d`.
9. **Uniform versus pointwise:** uniform.
10. **Aspirational theorem schema:** `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED` — every finite-VC class admits `poly(d,log T) T^{1-c}` expected combined error against legal adaptive injections.
11. **Structural component:** a restriction-tree compression lemma controls all data-dependent version spaces encountered by an adaptive learner using VC alone.
12. **Positive component:** substitute the lemma for Yu–Blanchard's finite-reduction-dimension union bound inside AbstainBoost.
13. **Negative component:** a finite-VC restriction tree violating the lemma must be converted into the G02-L hard family, not merely reported.
14. **Matching/tightness target:** universal polynomial exponent, with `Omega(sqrt T)` lower retained.
15. **ML consequence:** VC suffices without knowing the clean marginal even under reactive injections.
16. **Why surprising:** adaptivity contaminates the very history used to estimate shattering probabilities.
17. **Closest exact theorem:** Yu–Blanchard Thm. 2/5 and open question; Edelman–Goel resilient-score upper.
18. **Exact residual difference:** remove reduction/certificate restrictions without changing filtration or adding a marginal sampler.
19. **Central nonstandard bridge:** adaptive restriction-tree dichotomy/compression.
20. **Why remaining steps are standard/source-backed:** Yu–Blanchard boosting and concentration architecture supplies the downstream reduction if the uniform structural lemma is strong enough.
21. **Representative parameterized family:** depth-growing version-space restriction trees of finite-VC classes, including classes with uncontrolled reduction dimension.
22. **Mechanism-preservation map:** nodes are actual histories; corruptions depend only on prior nodes; clean points remain independent `mu` draws; indicator stays hidden.
23. **Positive kernel-certificate type:** general tree decomposition yielding polynomially many robust estimator states controlled by `d`.
24. **Negative kernel-certificate type:** a finite-VC robust cube that compiles into a legal indistinguishability lower bound.
25. **Quantifier-compilation requirement:** tree lemma must be uniform in horizon and class representation, with no class-dependent exponent.
26. **Strongest counterexample route:** adaptive restrictions generate superpolynomially many statistically indistinguishable states despite finite VC.
27. **Assumptions:** realizable clean labels; full feedback; information-theoretic class access.
28. **Assumption-removal opportunity:** later censored-feedback lift is source-backed but excluded here.
29. **Routine-composition risk:** medium; ordinary sequential symmetrization does not handle hidden arbitrary injections.
30. **Collision risk:** low-medium after current-source audit, zero novelty credit.
31. **Paper-floor risk:** low if all finite VC is resolved; fatal if only another structured family.
32. **Strongest Reviewer-2 sentence:** “Your restriction-tree lemma is simply reduction dimension under a new encoding.”
33. **Below-bar result:** halfspaces, a new geometric class, an exponent tweak, or an oracle-marginal upper.
34. **Failure probability by component:** structural lemma high; downstream lift medium; access audit medium-low; collision medium.
35. **Generation disposition:** `ADVANCE TO REPRESENTATIVE-KERNEL AUDIT AS A FORK OF THE G02 BOUNDARY PROGRAM`.

## G02-L — uniform-VC exponent obstruction

1. **Branch ID:** `G02-L`.
2. **Parent gap:** `R7-G02`.
3. **Type:** lower/boundary.
4. **Frozen source model:** same full-feedback adaptive unknown-marginal protocol and expected combined error.
5. **Native input/access:** fixed class for each family index, fixed unknown marginal/target, legal adversary.
6. **Unavailable information:** same as G02-U.
7. **Exact target quantity:** minimax expected combined error exponent.
8. **Exact quantifier string:** for every integer `k`, construct a fixed class `F_k` with `VC(F_k)=O(k)` and a legal adversary giving `Omega(T^{1-1/k})` for all sufficiently large `T`, with constants depending only on `k`; hence no universal exponent `c>0` exists. A pointwise-linear claim is not made without a separate single-class compilation.
9. **Uniform versus pointwise:** refutes Uniform-VC only; compatible with Pointwise-Class.
10. **Aspirational theorem schema:** `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED` — finite VC has no uniform adaptive sublinear exponent, with matching certificate-controlled positive rates.
11. **Structural component:** depth-`k` extension-robust hidden-coupon/restriction tree.
12. **Positive component:** upper for finite robust-certificate rank from the existing resilient-score framework.
13. **Negative component:** iterated indistinguishability yields exponent `1-1/k`.
14. **Matching/tightness target:** match the rank-dependent upper exponent, then let `k` grow across fixed classes.
15. **ML consequence:** VC alone gives pointwise learnability at best; rate needs a second structural parameter.
16. **Why surprising:** all classes remain finite VC and clean-label realizable, yet adaptive contamination can make the exponent arbitrarily poor.
17. **Closest exact theorem:** Edelman–Goel `Omega(sqrt T)` VC-1 lower and resilient-score upper; Yu–Blanchard structured adaptive upper/lower tradeoff.
18. **Exact residual difference:** an exponent hierarchy that negates the universal-VC open quantifier without claiming a single linear-hard class.
19. **Central nonstandard bridge:** iterate the hidden-coupon lower while controlling VC and using one fixed class per `k` for all horizons.
20. **Why remaining steps are standard/source-backed:** Yao/coupon templates and certificate upper are available once the robust tree is constructed.
21. **Representative parameterized family:** recursively composed path/coupon concept classes `F_k` with extension-stable ambiguous nodes.
22. **Mechanism-preservation map:** marginal fixed before play; an oblivious lower is permitted but each clean draw remains iid; no current-action reaction; label always from fixed `f*`.
23. **Positive kernel-certificate type:** explicit finite robust certificate of rank `k` yielding the source upper.
24. **Negative kernel-certificate type:** full hard distribution plus per-round error accounting and VC certificate for `F_k`.
25. **Quantifier-compilation requirement:** `F_k` must not depend on `T`; lower constants must not nullify comparison with `poly(k)T^{1-c}`.
26. **Strongest counterexample route:** Yu–Blanchard finite reduction dimension may give a uniform `T^{3/4}` upper for the proposed `F_k`, contradicting `k>4` lower.
27. **Assumptions:** information-theoretic learner; full feedback; realizability.
28. **Assumption-removal opportunity:** an oblivious hard adversary would be stronger evidence and avoids timing concerns.
29. **Routine-composition risk:** medium; one-level coupon lower is known, but iteration/VC control is not.
30. **Collision risk:** medium.
31. **Paper-floor risk:** low if it truly refutes the universal exponent and matches a structural upper; high if only one new exponent.
32. **Strongest Reviewer-2 sentence:** “For every fixed finite class, reduction dimension may already force a better upper; your horizon-independent lower family cannot exist.”
33. **Below-bar result:** a horizon-dependent class sequence, `Omega(sqrt T)` reproof, or a lower for one structured class.
34. **Failure probability by component:** horizon-independent construction high; VC preservation medium-high; exponent lower high; matching upper medium.
35. **Generation disposition:** `ADVANCE TO REPRESENTATIVE-KERNEL AUDIT AS THE NEGATIVE FORK OF THE G02 BOUNDARY PROGRAM`.

## G02-C — extension-robust restriction-rank characterization

1. **Branch ID:** `G02-C`.
2. **Parent gap:** `R7-G02`.
3. **Type:** characterization.
4. **Frozen source model:** same full-feedback adaptive unknown-marginal protocol.
5. **Native input/access:** combinatorial class/version-space structure; no learned marginal.
6. **Unavailable information:** minimax value is forbidden from the parameter definition.
7. **Exact target quantity:** a purely combinatorial extension-robust restriction-tree rank `rho(F)` built from finite labeled restrictions and future consistent extensions.
8. **Exact quantifier string:** controlled finite rank iff sublinear expected combined error, with explicit rank-to-rate upper and hard-tree lower; then determine whether `VC(F)<infinity` uniformly bounds `rho` or admits an unbounded hierarchy.
9. **Uniform versus pointwise:** characterization separates them explicitly.
10. **Aspirational theorem schema:** `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED` — a native restriction-tree rank is necessary and sufficient, and its relation to VC resolves the adaptive all-finite-VC cell.
11. **Structural component:** finite-tree rank uses only version-space restrictions and extension-stable label witnesses, analogous in form but not definition to Littlestone rank.
12. **Positive component:** finite rank constructs a resilient score/reduction cover and sublinear learner.
13. **Negative component:** unbounded rank produces the same-interface hard tree; infinite rank would yield pointwise linear hardness.
14. **Matching/tightness target:** rate exponent controlled by rank on both sides.
15. **ML consequence:** tells practitioners which class representations support reliable abstention without marginal access.
16. **Why surprising:** VC controls one-shot label patterns but not necessarily adaptive families of restricted version spaces.
17. **Closest exact theorem:** Yu reduction dimension; Edelman resilient score, inference and certificate dimensions; Littlestone rank analogy.
18. **Exact residual difference:** necessity plus a single native rank and an explicit relation/separation to all four source notions.
19. **Central nonstandard bridge:** learner-to-finite-robust-witness extraction, equivalently hard-tree construction when extraction fails.
20. **Why remaining steps are standard/source-backed:** resilient-score upper and Yao/online-tree lower templates become available after the dichotomy.
21. **Representative parameterized family:** finite-depth restriction trees with nodes `V(S)` and extension-robust ambiguous tuples; depth and class dimension grow.
22. **Mechanism-preservation map:** tree edges are legal prior-history restrictions and never reveal the corruption indicator or current action.
23. **Positive kernel-certificate type:** recursive tree decomposition into bounded robust witnesses with a quantitative rank certificate.
24. **Negative kernel-certificate type:** explicit unbounded-rank finite-VC tree plus marginal/adversary and error lower certificate.
25. **Quantifier-compilation requirement:** an unbounded sequence attacks only Uniform-VC unless compiled to one finite-VC class; this distinction is built into the statement.
26. **Strongest counterexample route:** `rho` collapses to resilient/certificate dimension or encodes the target game and becomes circular.
27. **Assumptions:** full feedback, realizable labels, information-theoretic class access.
28. **Assumption-removal opportunity:** later computational/oracle characterization, not part of this Program.
29. **Routine-composition risk:** high unless necessity is genuinely new and rank separations are explicit.
30. **Collision risk:** medium-high with Edelman–Goel's requested characterizing dimension.
31. **Paper-floor risk:** low if necessary/sufficient and all-finite-VC relation are both settled; fatal if either is omitted.
32. **Strongest Reviewer-2 sentence:** “This is resilient score with a tree wrapper; the hard part—whether VC controls it—remains a second theorem.”
33. **Below-bar result:** sufficiency only, a renamed certificate dimension, or characterization with the VC relation left open.
34. **Failure probability by component:** non-circular definition medium-high; necessity high; VC relation high; source-backed reductions medium.
35. **Generation disposition:** `ADVANCE ONLY MERGED WITH G02-U/G02-L; NOT A STANDALONE PROGRAM`.

