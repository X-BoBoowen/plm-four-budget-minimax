# SR-1 Corrected Adoption Cards

These cards are audit records, not Ideas, Programs, theorem proposals, or
novelty claims. Every card uses the PI-prescribed 20-field schema exactly.

## XOP-001

1. **External Problem ID:** `XOP-001`.
2. **title:** LeJEPA encoder/latent dimension mismatch.
3. **primary source complete bibliographic information:** David Klindt, Yann LeCun, and Randall Balestriero, *When Does LeJEPA Learn a World Model?*, arXiv:2605.26379v1, 2026.
4. **primary URL/OpenReview/arXiv/DOI:** `https://arxiv.org/html/2605.26379`; arXiv:2605.26379.
5. **exact short quotation:** “Understanding this interaction is an important open problem with direct consequences for JEPA design.”
6. **exact locus:** Section 7, “What if the dimension is wrong?”, arXiv HTML lines 312--314.
7. **faithful formal statement:** In the source's population LeJEPA objective and Gaussian world, determine the global-optimum representation behavior when encoder output dimension `m` differs from latent dimension `n`: subspace selection versus superposition for `m<n`, and collapse versus redundancy for `m>n`.
8. **learner/system:** population LeJEPA encoder `h=f\circ g` with alignment and SIGReg Gaussian-output constraint.
9. **native access and unavailable information:** positive observation pairs from the stationary Gaussian additive-noise world are native; latent coordinates and the unknown observation map are unavailable to the learner.
10. **assumptions:** independent standard-Gaussian latents, stationary OU positive-pair transition, measurable encoder, exact standard-Gaussian output, and population/global optimum.
11. **quantifier order:** for every source-admissible world and each stated dimension relation, characterize global optima of the corresponding `m`-output objective; no new metric or learner is introduced.
12. **dimension/asymptotic regime:** proved source theorem has `m=n`; unresolved regimes are exactly `m<n` and `m>n`, at population level.
13. **known theorem/result:** for `m=n`, the source proves recovery up to an orthogonal linear transformation under its Gaussian-world assumptions.
14. **exact unresolved residual:** which subspace or superposition the objective selects for `m<n`, and whether extra coordinates collapse or encode redundancy for `m>n`.
15. **later-work collision status:** `NO DIRECT RESOLUTION FOUND — QUALIFIED`; the follow-up horizon is short and the verdict gives no novelty credit.
16. **historical-distinction status:** genuinely external and distinct from `R9-HX-038`/F12 because it studies a fixed native objective rather than recovery of an unavailable semantic latent grouping.
17. **why important to ML/ICLR:** output width is a concrete JEPA design choice, and the source directly links the unresolved interaction to JEPA design.
18. **theoretical understanding changed if resolved:** it would determine whether dimension mismatch has objective-imposed representation structure or is dominated by measurable-map ambiguity.
19. **paper-scale theorem-stack plausibility:** the frozen audit found possible structural space across undercomplete, matched, and overcomplete regimes, but no paper credit; viability depends on a non-routine overcomplete optimizer result rather than the matched boundary alone.
20. **disposition and maximum risk:** `EXTERNALLY SOURCED PROBLEM — ELIGIBLE FOR PI CONSIDERATION OF ONE BOUNDED KERNEL DESIGN`, with zero scientific credit; maximum risk is that arbitrary measurable encoders make `m>n` geometry pathological and that adding regularity would change the source problem.

## XOP-002

1. **External Problem ID:** `XOP-002`.
2. **title:** non-Gaussian first-harmonic LeJEPA identifiability.
3. **primary source complete bibliographic information:** David Klindt, Yann LeCun, and Randall Balestriero, *When Does LeJEPA Learn a World Model?*, arXiv:2605.26379v1, 2026.
4. **primary URL/OpenReview/arXiv/DOI:** `https://arxiv.org/html/2605.26379`; arXiv:2605.26379.
5. **exact short quotation:** “A rigorous treatment of this non-Gaussian generalization is an interesting direction”.
6. **exact locus:** Appendix F, “Beyond Gaussian latents,” arXiv HTML lines 895--898.
7. **faithful formal statement:** under i.i.d. latent coordinates drawn from one arbitrary distribution with identical transition structure, rigorously treat the source's simultaneous first-harmonic representation and orthogonal-plus-shared-monotone identifiability claim.
8. **learner/system:** the source's simultaneous LeJEPA/SIGReg objective.
9. **native access and unavailable information:** source-defined positive pairs are native; latent coordinates and the unknown nonlinear observation map are unavailable.
10. **assumptions:** i.i.d. latent coordinates from one common arbitrary distribution, identical transition structure, and the source's Sturm--Liouville framework.
11. **quantifier order:** the common latent distribution and transition imply common spectra; the requested treatment concerns the resulting simultaneous top-eigenspace representation.
12. **dimension/asymptotic regime:** `d` simultaneous outputs for `d` latent coordinates; no finite-sample regime is specified.
13. **known theorem/result:** in the Gaussian boundary case, first harmonics are identities and the source proves linear orthogonal identifiability.
14. **exact unresolved residual:** a rigorous treatment of the stated non-Gaussian first-harmonic generalization.
15. **later-work collision status:** `NO DIRECT RESOLUTION FOUND — QUALIFIED`; this gives no novelty credit.
16. **historical-distinction status:** genuinely external and distinct from hidden-grouping recovery, but distinctness does not cure standardness.
17. **why important to ML/ICLR:** it would broaden the distributional scope of identifiability theory for a current self-supervised objective.
18. **theoretical understanding changed if resolved:** it would replace Gaussian linear recovery by the source's shared-monotone first-harmonic representation boundary.
19. **paper-scale theorem-stack plausibility:** fails the frozen floor because the source already supplies the operator, spectral ordering, target eigenspace, and SFA/Sturm--Liouville route; the residual is routine rigorous treatment.
20. **disposition and maximum risk:** CLOSED at `E6 — standard mathematics or routine extension`; maximum risk is direct reduction to established SFA/Sturm--Liouville theory.

## XOP-003

1. **External Problem ID:** `XOP-003`.
2. **title:** finite-sample/nonlinear/partial-observation extensions of controlled-world identifiability.
3. **primary source complete bibliographic information:** Xiangteng Zhang, Yang Guan, Bo Zhang, Hongyang Li, Ya-Qin Zhang, and Shengbo Eben Li, *On the Identifiability of Controlled World Models*, arXiv:2607.22430v2, 2026.
4. **primary URL/OpenReview/arXiv/DOI:** `https://arxiv.org/html/2607.22430v2`; arXiv:2607.22430.
5. **exact short quotation:** “Future work should extend these guarantees to finite-sample settings and to nonlinear or partially observed dynamics.”
6. **exact locus:** Conclusion, arXiv HTML lines 253--256.
7. **faithful formal statement:** no exact statement is recoverable; the source combines finite-sample, nonlinear-dynamics, and partial-observation directions without selecting a model class, learner, error target, or quantifier structure.
8. **learner/system:** encoder plus action-conditioned predictor in the proved population model.
9. **native access and unavailable information:** behavior-policy transition tuples are native; latent state and true controlled dynamics are unavailable; finite-sample access is unstated.
10. **assumptions:** the proved result uses invertible observations, stationary linear-Gaussian latent dynamics, exact representation constraint, and a rich continuous predictor; the future-work sentence does not say which persist.
11. **quantifier order:** not recoverable from the source future-work statement.
12. **dimension/asymptotic regime:** fixed dimensions in the proved theorem; extension regime and finite-sample asymptotics are unstated.
13. **known theorem/result:** the source proves population joint representation/transition identifiability and error-amplification results in its restricted setting.
14. **exact unresolved residual:** no single exact residual is specified among finite-sample, nonlinear, and partially observed extensions.
15. **later-work collision status:** not reached after fatal E2 under the sequential stop rule.
16. **historical-distinction status:** ambiguous/under-specified adjacency to historical quantifier-mismatch and double-bridge failures; no old object was revived.
17. **why important to ML/ICLR:** controlled world models under finite data and nonlinear or partial observation are important, but importance does not repair formulation.
18. **theoretical understanding changed if resolved:** indeterminate because the source does not select which guarantee or regime is to be resolved.
19. **paper-scale theorem-stack plausibility:** indeterminate and unauditable without adding a dynamics class, observation model, learner, and conclusion, which would violate faithfulness.
20. **disposition and maximum risk:** `UNDER-SPECIFIED EXTERNAL PROBLEM — NOT ADOPTABLE`, closed at E2; maximum risk is that any repair makes SR-1 the problem author.
