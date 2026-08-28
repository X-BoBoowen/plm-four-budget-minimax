# SR-1 Adoption Cards

These cards are audit records, not Ideas, Programs, theorem proposals, or
novelty claims.

## XOP-001

1. **External problem ID:** `XOP-001`.
2. **Working descriptor:** LeJEPA encoder/latent dimension mismatch.
3. **Primary source:** Klindt, LeCun, Balestriero (2026), arXiv:2605.26379v1.
4. **Exact locus:** Section 7, “What if the dimension is wrong?”, lines 312--314 of the arXiv HTML rendering.
5. **Short source quote:** recorded in `EXPLICIT_OPEN_PROBLEM_LEDGER.md` (13 words).
6. **Source-defined ML phenomenon:** representation learned by alignment plus Gaussian output regularization when representation and latent dimensions differ.
7. **Native learner/system:** population LeJEPA encoder `h=f\circ g`.
8. **Native input/access:** positive observation pairs from the source's stationary Gaussian additive-noise world; no latent observations supplied to the learner.
9. **Explicitly unavailable information:** latent coordinates and the unknown observation map.
10. **Source setting/assumptions:** Gaussian independent latents, OU positive-pair transition, measurable encoder, exact standard-Gaussian output, population/global optimum.
11. **Faithful exact problem:** determine source-listed subspace/superposition behavior for `m<n` and collapse/redundancy behavior for `m>n` under the unchanged objective.
12. **Quantifiers/dimension regime:** for each source-admissible world and each `m<n` or `m>n`, characterize global optima of the `m`-output objective; no new success metric.
13. **Known boundary:** at `m=n`, the source proves orthogonal linear recovery.
14. **Why ML/ICLR relevant:** output width is a concrete JEPA design choice, and the source explicitly ties the open interaction to JEPA design.
15. **Low-compute fit:** the core is a population spectral/measure-theoretic question; no large model or GPU evidence is required to state or attack it.
16. **Forward-collision verdict:** `NO DIRECT RESOLUTION FOUND — QUALIFIED`; follow-up horizon is short.
17. **Historical verdict:** genuinely external and distinct from F12's hidden-grouping oracle failure.
18. **First fatal gate:** none; E1--E10 passed. E10 records only that a finite-dimensional restriction of the unchanged objective exists; no kernel is designed.
19. **Strongest Reviewer-2 objection:** arbitrary measurable encoders can implement pathological measure-space isomorphisms for `m>n`, so ordinary geometric talk about extra dimensions may be meaningless unless the source problem itself forces regularity; adding regularity would be forbidden theorem drift.
20. **Disposition:** `EXTERNALLY SOURCED PROBLEM — ELIGIBLE FOR PI CONSIDERATION OF ONE BOUNDED KERNEL DESIGN`; zero scientific credit.

## XOP-002

1. **External problem ID:** `XOP-002`.
2. **Working descriptor:** non-Gaussian first-harmonic LeJEPA identifiability.
3. **Primary source:** Klindt, LeCun, Balestriero (2026), arXiv:2605.26379v1.
4. **Exact locus:** Appendix F, “Beyond Gaussian latents,” lines 895--898.
5. **Short source quote:** recorded in `EXPLICIT_OPEN_PROBLEM_LEDGER.md` (11 words; cumulative SRC-001 quoted text is 24 words).
6. **Source-defined ML phenomenon:** simultaneous self-supervised representations under common non-Gaussian latent marginals and transitions.
7. **Native learner/system:** the same simultaneous LeJEPA/SIGReg objective.
8. **Native input/access:** source-defined positive pairs; no latent labels.
9. **Explicitly unavailable information:** latent coordinates and unknown nonlinear observation map.
10. **Source setting/assumptions:** i.i.d. latent coordinates from one arbitrary distribution, identical transition structure, source's Sturm--Liouville framework.
11. **Faithful exact problem:** rigorous treatment of top first-harmonic eigenspace recovery and orthogonal-plus-shared-monotone identifiability.
12. **Quantifiers/dimension regime:** simultaneous `d` outputs for `d` latent coordinates under the common distribution/transition conditions.
13. **Known boundary:** Gaussian first harmonics are identities and give linear orthogonal identifiability.
14. **Why ML/ICLR relevant:** it would widen the distributional scope of an identifiability guarantee for a current SSL objective.
15. **Low-compute fit:** analytic/spectral; no GPU dependency.
16. **Forward-collision verdict:** `NO DIRECT RESOLUTION FOUND — QUALIFIED`.
17. **Historical verdict:** external and distinct from hidden-grouping recovery.
18. **First fatal gate:** `E6 — standard mathematics or routine extension`.
19. **Strongest Reviewer-2 objection:** the source already states the operator, spectral ordering, first-harmonic span, and equivalence, making the residual rigorous treatment a likely standard SFA/Sturm--Liouville specialization.
20. **Disposition:** CLOSED; no portfolio entry and no replacement generated.

## XOP-003

1. **External problem ID:** `XOP-003`.
2. **Working descriptor:** finite-sample/nonlinear/partial-observation extensions of controlled-world identifiability.
3. **Primary source:** Zhang et al. (2026), arXiv:2607.22430v2.
4. **Exact locus:** Conclusion, lines 253--256.
5. **Short source quote:** recorded in `EXPLICIT_OPEN_PROBLEM_LEDGER.md` (15 words).
6. **Source-defined ML phenomenon:** joint representation and controlled-transition identifiability outside the proved population linear-Gaussian setting.
7. **Native learner/system:** encoder plus action-conditioned predictor.
8. **Native input/access:** behavior-policy transition tuples; finite-sample details unstated.
9. **Explicitly unavailable information:** latent state and true controlled dynamics.
10. **Source setting/assumptions:** proved setting is invertible observation, stationary linear Gaussian latent dynamics, exact representation constraint, rich continuous predictor.
11. **Faithful exact problem:** unavailable; the future-work sentence combines three directions without a selected model or guarantee.
12. **Quantifiers/dimension regime:** not recoverable from the source statement.
13. **Known boundary:** the source's population joint-identifiability and error-amplification theorems in its restricted setting.
14. **Why ML/ICLR relevant:** world-model learning under finite data and nonlinear/partial observation is important, but importance does not repair exactness.
15. **Low-compute fit:** indeterminate because the problem is not defined.
16. **Forward-collision verdict:** not reached after E2.
17. **Historical verdict:** under-specified adjacency to past quantifier/double-bridge failures; no revival adopted.
18. **First fatal gate:** `E2 — no faithful exact formalization` (E3 would also be implicated if repaired).
19. **Strongest Reviewer-2 objection:** selecting a dynamics class, observation model, learner, and error theorem would make SR-1 the problem author rather than adopter.
20. **Disposition:** `UNDER-SPECIFIED EXTERNAL PROBLEM — NOT ADOPTABLE`; closed.
