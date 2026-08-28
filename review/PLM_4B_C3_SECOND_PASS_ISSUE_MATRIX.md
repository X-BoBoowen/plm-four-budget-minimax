> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# Candidate-C3 second-pass unified issue matrix

This matrix separates mathematical defects, definition omissions, attribution gaps, theorem-domain limitations, and process residuals. Severity words are preserved from the originating return; the PI disposition is based on direct Candidate/source checks, not votes.

## A0-I01 — Walsh covariate marginal and group size

1. **Unified issue ID:** A0-I01.
2. **Proposed by:** G/Omega (`ISSUE-DEF-01`).
3. **Original severity:** MINOR, confirmed local omission.
4. **Exact PDF/TeX locator:** PDF pp. 21, 23, 25, 27; `appendices/C_q_p_lower.tex:168`, `D_o_lower.tex:17`, `E_ab_lower.tex:15`, `F_m_lower.tex:17`.
5. **Claim/definition/proof step:** Walsh functions are mean zero, unit norm, and mutually orthogonal in `L2(P_X)`.
6. **Reviewer evidence:** the text names a finite dyadic cube but not `P_X` or the number of available nonconstant characters.
7. **Other independent check:** M and S checked Walsh-budget/Gram uses but did not flag the missing declaration; direct TeX check confirms omission.
8. **Reviewer disagreement:** no mathematical disagreement; M/S implicitly supplied the intended law.
9. **Headline-theorem impact:** none after local definition; without the definition the printed hard-family certificate is formally incomplete.
10. **Novelty impact:** none.
11. **ICLR-significance impact:** negligible; leaving it open damages rigor perception.
12. **Actually satisfied in Candidate-C3:** no.
13. **Minimum repair:** “Whenever `p` Walsh directions are required, let `m=ceil(log_2(p+1))`, take `X` uniform (Haar) on `G_m=(Z/2Z)^m`, and choose any `p` distinct nonzero characters `phi_j(x)=(-1)^{<j,x>}`.” State that D–F use this convention.
14. **Changes model/theorem:** no; it instantiates an unspecified legal `P_X`.
15. **New mathematics needed:** no.
16. **New literature needed:** no.
17. **Nine-page main-text cost:** zero; appendix-only one-sentence definition.
18. **PI disposition:** CONFIRMED.
19. **Action:** MUST FIX.
20. **Reviewer-response sentence:** “We now specify the uniform Haar law and a group dimension providing at least `p` nonconstant Walsh characters; no rate, witness, or theorem field changes.”

## A0-I02 — Figure 1 script availability and exact path

1. **Unified issue ID:** A0-I02.
2. **Proposed by:** G/Omega (`ISSUE-REPRO-01`).
3. **Original severity:** MINOR / NOT ASSESSABLE.
4. **Exact PDF/TeX locator:** PDF p. 10 Reproducibility Statement; project `paper/iclr2027_candidate_c3/figures/+generate_theory_summary.py`.
5. **Claim/definition/proof step:** the named script regenerates Figure 1.
6. **Reviewer evidence:** script was absent from the deliberately minimal G blind packet.
7. **Other independent check:** direct project audit finds the exact path and SHA `697B...BC33`; clean temporary execution produced 240-row CSV and PNG byte-identical to protected outputs. PDF differs in five CreationDate bytes only; SVG differs only in timestamp/generated element IDs.
8. **Reviewer disagreement:** none; G explicitly limited the concern to packet availability.
9. **Headline-theorem impact:** none.
10. **Novelty impact:** none.
11. **ICLR-significance impact:** none; source-release hygiene only.
12. **Actually satisfied in Candidate-C3:** yes in the project source tree; not in G's role-isolated packet.
13. **Minimum repair:** include script plus minimal run instructions in any final source/supplementary release; do not add it to a blind-review packet whose whitelist excludes code unless that protocol changes.
14. **Changes model/theorem:** no.
15. **New mathematics needed:** no.
16. **New literature needed:** no.
17. **Nine-page main-text cost:** zero.
18. **PI disposition:** FALSE POSITIVE as a manuscript/source-tree defect; CONFIRMED as a packet-scope observation.
19. **Action:** SHOULD FIX at final source packaging, not in Candidate text.
20. **Reviewer-response sentence:** “The cited script exists at the printed path and reproduces the data/raster exactly; its omission was caused by the general-review blind-package whitelist.”

## A0-I03 — Explicit Jin theorem-level differential

1. **Unified issue ID:** A0-I03.
2. **Proposed by:** G/Omega (`ISSUE-NOV-01`); S independently classifies both Jin results as partial overlap.
3. **Original severity:** MODERATE; novelty positioning gap.
4. **Exact PDF/TeX locator:** PDF p. 9, Section 11/Table 5; `main.tex:430`; Jin–Mackey–Syrgkanis Thm. B.1 PDF p. 26; Jin–Syrgkanis Thm. 7.5/Remark 7.1 PDF pp. 29–30.
5. **Claim/definition/proof step:** the residual O/P lower mechanisms are not routine consequences of the closest PLM lower theorems.
6. **Reviewer evidence:** Candidate cites the Jin line generically but does not compare estimand, loss, access, variance, nuisance coordinates, or quantifiers.
7. **Other independent check:** primary-text F3 audit confirms B.1 is a binary-treatment fixed-pilot quantile lower and 7.5 is an anchored ECC quantile lower; neither is the four-budget constant-variance Q1 experiment.
8. **Reviewer disagreement:** none on collision; M did not perform a broad novelty audit, S/G found no direct collision.
9. **Headline-theorem impact:** none.
10. **Novelty impact:** material to defensibility; no blocking collision found.
11. **ICLR-significance impact:** material; closest ancestry must be visible to an AC.
12. **Actually satisfied in Candidate-C3:** only partially through generic citation.
13. **Minimum repair:** add a compact main-text theorem-field row or paragraph distinguishing target, binary/fixed-v law, pilot/class access, quantile/expected-L1 loss, and absence of approximation/stochastic splitting.
14. **Changes model/theorem:** no.
15. **New mathematics needed:** no.
16. **New literature needed:** no new search; authenticated primary full texts suffice.
17. **Nine-page main-text cost:** about 5–7 lines, paid by compressing repeated claim-boundary prose.
18. **PI disposition:** CONFIRMED.
19. **Action:** MUST FIX.
20. **Reviewer-response sentence:** “We added a theorem-field comparison showing why the anchored binary-pilot coefficient/ECC lower bounds do not preserve the four-budget, constant-variance, expected-L1 Q1 experiment and hence do not routinely imply O/P.”

## A0-I04 — Exact boundary of the COLT open-problem claim

1. **Unified issue ID:** A0-I04.
2. **Proposed by:** G/Omega (`ISSUE-SCOPE-01` question 2); S likewise calls COLT a strong precursor with a broader/different field.
3. **Original severity:** MODERATE scope/positioning.
4. **Exact PDF/TeX locator:** PDF pp. 8–9, Sections 10–11; `main.tex:420–464`; Gu (2025) COLT theorem/open-gap statement.
5. **Claim/definition/proof step:** which version of the four-budget PLM gap is closed.
6. **Reviewer evidence:** Candidate freezes constant conditional variance, expected L1, represented M1 access, known budgets, and Q1 pair-specific rules; the compressed COLT statement is not identical.
7. **Other independent check:** S full-text comparison and F3 audit agree.
8. **Reviewer disagreement:** none.
9. **Headline-theorem impact:** none.
10. **Novelty impact:** prevents an overbroad “solves the open problem” reading.
11. **ICLR-significance impact:** mixed: honesty helps; the narrowing remains a real scope cost.
12. **Actually satisfied in Candidate-C3:** partly; the paper says “one frozen native model” but does not list the residual COLT fields in one decisive sentence.
13. **Minimum repair:** state in main text that the result closes the bounded fixed-variance expected-L1 represented-public-pair version, while heteroskedastic/broader loss and common/adaptive rules remain unresolved.
14. **Changes model/theorem:** no.
15. **New mathematics needed:** no.
16. **New literature needed:** no.
17. **Nine-page main-text cost:** 3–4 lines, paid by compressing repeated nonclaim lists.
18. **PI disposition:** CONFIRMED.
19. **Action:** MUST FIX.
20. **Reviewer-response sentence:** “We now identify exactly the COLT formulation fields resolved here and list the broader fields that remain outside the theorem.”

## A0-I05 — Pair-specific Borel decision rules

1. **Unified issue ID:** A0-I05.
2. **Proposed by:** S (`S-01`, Major); G (`ISSUE-SCOPE-01`, Moderate).
3. **Original severity:** Major scope/significance; not a correctness failure.
4. **Exact PDF/TeX locator:** PDF pp. 1–2, abstract/equation (4)/Table 1; `main.tex:33,95–124,392`.
5. **Claim/definition/proof step:** Q1 permits one Borel rule `delta_Gamma` per public pair.
6. **Reviewer evidence:** this is weaker than a single common rule across all abstract pairs.
7. **Other independent check:** M and G independently verified that upper/lower quantifiers respect the printed order.
8. **Reviewer disagreement:** no correctness disagreement; only significance weight differs.
9. **Headline-theorem impact:** constitutive of the printed theorem.
10. **Novelty impact:** narrows the residual claim to this exact access model.
11. **ICLR-significance impact:** substantial scope discount.
12. **Actually satisfied in Candidate-C3:** yes, explicitly in the abstract, setup, and audit table.
13. **Minimum repair:** keep the phrase in the first theorem-story paragraph and avoid “universal estimator” language; no quantifier change.
14. **Changes model/theorem:** no.
15. **New mathematics needed:** no for disclosure; a common-rule theorem would be new science.
16. **New literature needed:** no.
17. **Nine-page main-text cost:** zero through replacement, not addition.
18. **PI disposition:** SCOPE LIMITATION.
19. **Action:** DISCLOSE.
20. **Reviewer-response sentence:** “Our minimax value is deliberately pair-specific; we have moved that qualifier to the first statement of the contribution and make no common-rule claim.”

## A0-I06 — Lower components may use different public pairs

1. **Unified issue ID:** A0-I06.
2. **Proposed by:** S (`S-02`, Major); initially attacked and cleared by M/G.
3. **Original severity:** Major interpretive limitation; mathematical assembly PASS.
4. **Exact PDF/TeX locator:** PDF pp. 1, 6, 29; `main.tex:33,266–283`; Appendix G (G.1)–(G.3).
5. **Claim/definition/proof step:** five component bounds lower-bound one outer-supremum scalar via a maximum, then deterministic max-to-sum algebra.
6. **Reviewer evidence:** no one fixed pair is proved to exhibit all five hardness mechanisms simultaneously.
7. **Other independent check:** M and G independently recomputed the max-not-sum logic and found it valid.
8. **Reviewer disagreement:** no correctness disagreement; S objects to possible reader interpretation.
9. **Headline-theorem impact:** valid for Q1; invalidates only a stronger single-pair interpretation.
10. **Novelty impact:** residual theorem remains matching worst-public-pair law, not a universal per-pair decomposition.
11. **ICLR-significance impact:** moderate scope discount.
12. **Actually satisfied in Candidate-C3:** disclosed in main text, but not unmistakably in the abstract's “five independent mechanisms” phrase.
13. **Minimum repair:** add “not one-pair simultaneous hardness” immediately after the first lower-bound summary.
14. **Changes model/theorem:** no.
15. **New mathematics needed:** no; a single-pair lower would be new science.
16. **New literature needed:** no.
17. **Nine-page main-text cost:** one sentence, paid by shortening duplicate lower-assembly explanation.
18. **PI disposition:** SCOPE LIMITATION.
19. **Action:** MUST FIX as interpretation disclosure.
20. **Reviewer-response sentence:** “The lower bound takes a maximum across legal pairs; we now state prominently that it is not a single-pair simultaneous-hardness theorem.”

## A0-I07 — Known exact budgets and operational meaning

1. **Unified issue ID:** A0-I07.
2. **Proposed by:** S (`S-03`, Major); G (`ISSUE-SCOPE-01`, Moderate).
3. **Original severity:** Major significance limitation.
4. **Exact PDF/TeX locator:** PDF pp. 1–2 and 7–9; `main.tex:33,75–93,122–124,324,360,466–471`.
5. **Claim/definition/proof step:** selector orientation and tuning use public upper budgets `(a,s,b,t)`.
6. **Reviewer evidence:** this is not adaptation to unknown or realized nuisance difficulty.
7. **Other independent check:** M/G verified that only declared inputs are used.
8. **Reviewer disagreement:** none on fact; M/G assign less significance penalty.
9. **Headline-theorem impact:** constitutive of current upper rule and risk.
10. **Novelty impact:** limits the claim to an oracle-information theorem.
11. **ICLR-significance impact:** one of the two strongest reject risks.
12. **Actually satisfied in Candidate-C3:** disclosure yes; a concrete operational interpretation is absent.
13. **Minimum repair:** give one non-theorem operational interpretation: class design supplies certified upper bounds (e.g. approximation guarantee plus finite-class/local-complexity certificate), used conservatively; explicitly distinguish certificates from realized errors.
14. **Changes model/theorem:** no.
15. **New mathematics needed:** no for an example grounded in definitions; unknown-budget adaptation would be new science.
16. **New literature needed:** no if stated as a definition-level instantiation; cite existing class-complexity machinery only if already in bibliography.
17. **Nine-page main-text cost:** 4–5 lines, paid by compressing repeated “not claimed” prose.
18. **PI disposition:** SCOPE LIMITATION.
19. **Action:** SHOULD FIX.
20. **Reviewer-response sentence:** “We interpret the budgets as conservative design-time certificates derived from class approximation and localized complexity bounds, not realized oracle errors, and we retain no unknown-budget claim.”

## A0-I08 — Complete represented public classes

1. **Unified issue ID:** A0-I08.
2. **Proposed by:** S (`S-03/S-12`); G (`ISSUE-SCOPE-01`).
3. **Original severity:** Major/moderate scope limitation.
4. **Exact PDF/TeX locator:** PDF pp. 2, 7–8, 11–12; `main.tex:75–93,122–124,329–340`; Appendix A.
5. **Claim/definition/proof step:** learner receives bounded countable pointwise-dense class representations enabling Borel selection.
6. **Reviewer evidence:** measurable coding is stronger access than an opaque black-box API and is not a polynomial-time oracle.
7. **Other independent check:** M verified M1 representation is sufficient; S/G agree it is coherent.
8. **Reviewer disagreement:** no.
9. **Headline-theorem impact:** needed for the current measurable-rule construction and class-specific risk definition.
10. **Novelty impact:** part of interface closure, not an algorithmic contribution.
11. **ICLR-significance impact:** moderate limitation.
12. **Actually satisfied in Candidate-C3:** yes and unusually explicit.
13. **Minimum repair:** retain examples of ordinary finite/countable/separable encoded classes and avoid calling this an implementable black-box oracle.
14. **Changes model/theorem:** no.
15. **New mathematics needed:** no for disclosure; a finite-oracle implementation would be new science.
16. **New literature needed:** no.
17. **Nine-page main-text cost:** zero; current M1 paragraph already pays it.
18. **PI disposition:** SCOPE LIMITATION.
19. **Action:** DISCLOSE.
20. **Reviewer-response sentence:** “M1 supplies a measurable representation, not efficient optimization; we retain this access boundary and give only standard encoded-class examples.”

## A0-I09 — Outer pair may vary with sample size and budget cell

1. **Unified issue ID:** A0-I09.
2. **Proposed by:** S (model/quantifier audit, Major interpretation).
3. **Original severity:** Major interpretive limitation; mathematical PASS.
4. **Exact PDF/TeX locator:** PDF pp. 2 and 7; `main.tex:102–110,364–368`.
5. **Claim/definition/proof step:** `GammaSet_{rho,n}(a,s,b,t)` is defined separately for each `n` and cell.
6. **Reviewer evidence:** finite hard dictionaries change dimension with the sample/budget; no fixed learner sequence is characterized.
7. **Other independent check:** M/G accepted the printed quantifier; direct TeX is explicit.
8. **Reviewer disagreement:** none on fact.
9. **Headline-theorem impact:** constitutive of the worst-pair minimax definition.
10. **Novelty impact:** narrows interpretation.
11. **ICLR-significance impact:** moderate.
12. **Actually satisfied in Candidate-C3:** yes, explicit twice.
13. **Minimum repair:** keep disclosure adjacent to equation (4); do not imply one fixed pair across `n`.
14. **Changes model/theorem:** no.
15. **New mathematics needed:** no for disclosure; fixed-pair-across-`n` is new science.
16. **New literature needed:** no.
17. **Nine-page main-text cost:** zero.
18. **PI disposition:** SCOPE LIMITATION.
19. **Action:** DISCLOSE.
20. **Reviewer-response sentence:** “The adversarial pair is fixed before data but may vary with `n` and the declared budget cell; the theorem does not characterize one fixed learner sequence.”

## A0-I10 — Constant conditional treatment-residual variance

1. **Unified issue ID:** A0-I10.
2. **Proposed by:** S (`S-04`, Major); G (`ISSUE-SCOPE-01`, Moderate).
3. **Original severity:** Major/moderate scope limitation, not a model inconsistency.
4. **Exact PDF/TeX locator:** PDF pp. 1–3 and 30; `main.tex:29–33,61–70,121,345–351`; Appendix A/H.
5. **Claim/definition/proof step:** every compatible law has `E[u^2|X]=v` for a law-specific constant `v in [v_-,v_+]`.
6. **Reviewer evidence:** homoskedasticity is stronger than overlap/nondegeneracy and is not a WLOG normalization.
7. **Other independent check:** M/G verified that all upper/lower witnesses remain inside the stated field; S independently verified the same.
8. **Reviewer disagreement:** none on correctness; breadth weighting differs.
9. **Headline-theorem impact:** essential to the current exact experiment, lower witnesses, and boundary statement; removal is not authorized.
10. **Novelty impact:** the O/P claim must be qualified by the fixed-variance field.
11. **ICLR-significance impact:** substantial scope discount.
12. **Actually satisfied in Candidate-C3:** fully defined in setup; abstract says “treatment-variance envelope” but not explicitly “constant conditional variance.”
13. **Minimum repair:** insert “constant conditional treatment-residual variance” in the abstract/first setup sentence and preserve the no-WLOG boundary.
14. **Changes model/theorem:** no.
15. **New mathematics needed:** no for positioning; heteroskedasticity is a scientific extension.
16. **New literature needed:** no.
17. **Nine-page main-text cost:** replacement-only, zero net lines.
18. **PI disposition:** SCOPE LIMITATION.
19. **Action:** MUST FIX as front-loaded scope disclosure.
20. **Reviewer-response sentence:** “We now state at first mention that the theorem assumes law-specific but conditionally constant treatment-residual variance; no heteroskedastic or WLOG claim is made.”

## A0-I11 — Shared envelope drives E/I/S boundary

1. **Unified issue ID:** A0-I11.
2. **Proposed by:** S (`S-04`); G (`ISSUE-SCOPE-01`).
3. **Original severity:** Major/moderate scope limitation.
4. **Exact PDF/TeX locator:** PDF pp. 1, 3, 7, 30; `main.tex:33,48,166,342–351,362,474–475`.
5. **Claim/definition/proof step:** one `B0` bounds `T` and `u`, so saturation forces `pi_0=0`.
6. **Reviewer evidence:** this is a model-specific support geometry, not a general overlap phase transition.
7. **Other independent check:** M and G independently rederived the support intersection.
8. **Reviewer disagreement:** none.
9. **Headline-theorem impact:** required for boundary strata, independent of interior O/P.
10. **Novelty impact:** boundary contribution must remain model-specific.
11. **ICLR-significance impact:** reduces generality but the exact boundary insight remains valid.
12. **Actually satisfied in Candidate-C3:** yes; “shared-envelope” and no-uniform-bridge language are explicit.
13. **Minimum repair:** none beyond preserving the qualifier during C4 compression.
14. **Changes model/theorem:** no.
15. **New mathematics needed:** no.
16. **New literature needed:** no.
17. **Nine-page main-text cost:** zero.
18. **PI disposition:** SCOPE LIMITATION.
19. **Action:** NO ACTION; preserve disclosure.
20. **Reviewer-response sentence:** “The E/I/S result is explicitly a shared-envelope support theorem, not a general overlap boundary.”

## A0-I12 — Expected-L1 risk only

1. **Unified issue ID:** A0-I12.
2. **Proposed by:** S scope audit.
3. **Original severity:** scope field, not an error.
4. **Exact PDF/TeX locator:** PDF pp. 1–3; `main.tex:29–33,95–100,124`.
5. **Claim/definition/proof step:** risk is expected absolute error, not squared loss, quantile risk, or confidence coverage.
6. **Reviewer evidence:** comparison with COLT/Jin must not silently change loss.
7. **Other independent check:** M/G both reviewed expected-loss testing and tail integration.
8. **Reviewer disagreement:** none.
9. **Headline-theorem impact:** defines the theorem.
10. **Novelty impact:** exact differential field.
11. **ICLR-significance impact:** limited; theoretical ML accepts expected-L1 minimax laws.
12. **Actually satisfied in Candidate-C3:** yes, abstract and theorem field.
13. **Minimum repair:** retain expected-L1 in the Jin/COLT comparison.
14. **Changes model/theorem:** no.
15. **New mathematics needed:** no.
16. **New literature needed:** no.
17. **Nine-page main-text cost:** zero.
18. **PI disposition:** SCOPE LIMITATION.
19. **Action:** DISCLOSE in the differential.
20. **Reviewer-response sentence:** “All comparisons now keep the expected-L1 loss field explicit; we make no squared-risk or confidence-coverage equivalence claim.”

## A0-I13 — No adaptation, computation, CI, causal, or empirical claim

1. **Unified issue ID:** A0-I13.
2. **Proposed by:** S (`S-11/S-12`); G scope assessment.
3. **Original severity:** Minor-to-moderate scope boundary.
4. **Exact PDF/TeX locator:** PDF pp. 1–2, 7–9; `main.tex:33,50,70–73,123–124,360,392–397,466–485`.
5. **Claim/definition/proof step:** statistical information-theoretic theorem only.
6. **Reviewer evidence:** Borel/countable selection is not polynomial time; PLM identification is not causal identification; known budgets are not adaptation.
7. **Other independent check:** all three reviewers agree the manuscript avoids these overclaims.
8. **Reviewer disagreement:** none.
9. **Headline-theorem impact:** none if boundaries remain intact.
10. **Novelty impact:** prevents misallocation of credit.
11. **ICLR-significance impact:** lowers immediate impact but increases claim honesty.
12. **Actually satisfied in Candidate-C3:** yes, repeatedly and in the abstract.
13. **Minimum repair:** none; do not delete these boundaries to make room.
14. **Changes model/theorem:** no.
15. **New mathematics needed:** each positive extension would need new science, but none is selected.
16. **New literature needed:** no.
17. **Nine-page main-text cost:** preserve concise abstract/Table 1 statements.
18. **PI disposition:** SCOPE LIMITATION.
19. **Action:** NO ACTION; preserve.
20. **Reviewer-response sentence:** “The theorem remains information-theoretic and statistical; we claim neither adaptation, efficient computation, confidence intervals, causality, nor empirical superiority.”

## A0-I14 — “Strict interior” terminology

1. **Unified issue ID:** A0-I14.
2. **Proposed by:** S (`S-05`, Minor).
3. **Original severity:** MINOR wording precision.
4. **Exact PDF/TeX locator:** PDF pp. 1 and 3, Figure 1(b); `main.tex:29,41,141–160,166`.
5. **Claim/definition/proof step:** stratum I is indexed by `0<v_-<B0^2`.
6. **Reviewer evidence:** if `v_+>=B0^2`, I can contain a saturated law; “interior” refers to slack in the admissible lower endpoint, not every law.
7. **Other independent check:** direct theorem-field check confirms the terminological ambiguity; no rate error follows.
8. **Reviewer disagreement:** none; M/G used the intended tuple-level meaning.
9. **Headline-theorem impact:** none.
10. **Novelty impact:** none.
11. **ICLR-significance impact:** small clarity gain.
12. **Actually satisfied in Candidate-C3:** intended meaning is inferable but not explicit at first use.
13. **Minimum repair:** define “interior/slack stratum” as lower-endpoint slack, or replace first use by “lower-endpoint slack stratum.”
14. **Changes model/theorem:** no.
15. **New mathematics needed:** no.
16. **New literature needed:** no.
17. **Nine-page main-text cost:** replacement-only.
18. **PI disposition:** CONFIRMED.
19. **Action:** MUST FIX.
20. **Reviewer-response sentence:** “We clarify that ‘interior’ names lower-endpoint envelope slack and does not assert that every compatible law is unsaturated.”

## A0-I15 — TAME upper ancestry

1. **Unified issue ID:** A0-I15.
2. **Proposed by:** S (`S-06`, Minor-to-Major if overclaimed); G ancestry audit.
3. **Original severity:** PASS as written; potential attribution risk.
4. **Exact PDF/TeX locator:** PDF pp. 1, 4, 8–9; `main.tex:50,200,432–450`.
5. **Claim/definition/proof step:** calibration/editing and two-branch minimum are TAME-derived.
6. **Reviewer evidence:** TAME Cor. 3.2 (3.7) maps exactly to `T_mu∧T_pi` at the remainder-architecture level.
7. **Other independent check:** primary-text F3 audit and all three reviewers agree.
8. **Reviewer disagreement:** none.
9. **Headline-theorem impact:** attribution only; Candidate's own upper work is global Q1/M1 closure.
10. **Novelty impact:** Candidate must claim no new generic editor/branch architecture.
11. **ICLR-significance impact:** inherited upper makes lower necessity the center.
12. **Actually satisfied in Candidate-C3:** yes, explicitly and equation-level.
13. **Minimum repair:** none; preserve mapping during revision.
14. **Changes model/theorem:** no.
15. **New mathematics needed:** no.
16. **New literature needed:** no.
17. **Nine-page main-text cost:** already paid.
18. **PI disposition:** FALSE POSITIVE as a current defect.
19. **Action:** NO ACTION; preserve attribution.
20. **Reviewer-response sentence:** “We continue to assign the editing objectives and branch minimum to TAME; our upper contribution is only the stated global measurable closure.”

## A0-I16 — `ab` and `M` ancestry

1. **Unified issue ID:** A0-I16.
2. **Proposed by:** S (`S-07`, Minor); G/M ancestry comments.
3. **Original severity:** PASS as written.
4. **Exact PDF/TeX locator:** PDF pp. 1, 6, 8–9; `main.tex:50,285–295,448–462`.
5. **Claim/definition/proof step:** Gu–Yin–Cai–Fan already owns the `q+AB+M` lower rate, including `ab` and `M`.
6. **Reviewer evidence:** Theorem A.1 directly displays the inherited lower.
7. **Other independent check:** primary-text F3 audit confirms.
8. **Reviewer disagreement:** none.
9. **Headline-theorem impact:** none.
10. **Novelty impact:** Candidate receives only native embedding/assembly credit for these components.
11. **ICLR-significance impact:** narrows headline novelty to O/P.
12. **Actually satisfied in Candidate-C3:** yes, repeatedly.
13. **Minimum repair:** optional appendix label “native re-proof of inherited component”; not required in the nine-page cut.
14. **Changes model/theorem:** no.
15. **New mathematics needed:** no.
16. **New literature needed:** no.
17. **Nine-page main-text cost:** zero.
18. **PI disposition:** FALSE POSITIVE as a current defect.
19. **Action:** NO ACTION.
20. **Reviewer-response sentence:** “The main text already assigns `q+AB+M`, including `ab` and `M`, to Gu–Yin–Cai–Fan and claims only native embedding/assembly here.”

## A0-I17 — Very recent literature and priority uncertainty

1. **Unified issue ID:** A0-I17.
2. **Proposed by:** S (`S-08`, Major for novelty confidence); G unresolved uncertainty.
3. **Original severity:** Major novelty-confidence limitation.
4. **Exact PDF/TeX locator:** PDF p. 9, scoped search statement; `main.tex:457–464`.
5. **Claim/definition/proof step:** no checked source directly collides with O/P.
6. **Reviewer evidence:** the closest 2026 sources are only months old; forward indexing is immature and submission timing is not authenticated.
7. **Other independent check:** G independently finds no direct collision but refuses priority inference; M leaves broad novelty unconfirmed.
8. **Reviewer disagreement:** none.
9. **Headline-theorem impact:** none absent a collision.
10. **Novelty impact:** prevents priority/“first” language.
11. **ICLR-significance impact:** residual uncertainty, not current rejection evidence.
12. **Actually satisfied in Candidate-C3:** yes; scoped non-hit is explicitly not treated as priority.
13. **Minimum repair:** preserve scoped wording; perform a separately authorized date-bounded refresh before submission, not in A0.
14. **Changes model/theorem:** no.
15. **New mathematics needed:** no.
16. **New literature needed:** later refresh only; current A0 sources suffice for the bounded revision.
17. **Nine-page main-text cost:** zero.
18. **PI disposition:** UNRESOLVED.
19. **Action:** DISCLOSE.
20. **Reviewer-response sentence:** “We make no priority claim; our statement is limited to the theorem fields checked up to the declared audit date.”

## A0-I18 — Independent human/formal proof verification remains absent

1. **Unified issue ID:** A0-I18.
2. **Proposed by:** M, S, and G as an explicit residual limitation.
3. **Original severity:** unconfirmed residual risk/process gate, not a confirmed error.
4. **Exact PDF/TeX locator:** proof Appendices B–H; project audit state rather than a theorem sentence.
5. **Claim/definition/proof step:** long upper chain and O/P constants have only AI red-team evidence in this intake.
6. **Reviewer evidence:** M independently derived all major nodes; G recalculated high-risk nodes; S did not formalize every constant; none is a genuine human audit.
7. **Other independent check:** provenance and AI-credit audit confirms human credit `0`.
8. **Reviewer disagreement:** none.
9. **Headline-theorem impact:** no known failure, but release confidence remains bounded.
10. **Novelty impact:** none.
11. **ICLR-significance impact:** not a paper contribution issue; it is a submission-quality gate.
12. **Actually satisfied in Candidate-C3:** mathematical text exists; independent-human verification does not.
13. **Minimum repair:** genuine independent human proof/source review after C4; do not simulate it with another AI prompt.
14. **Changes model/theorem:** no.
15. **New mathematics needed:** no unless human review discovers an issue.
16. **New literature needed:** no beyond human source verification.
17. **Nine-page main-text cost:** zero.
18. **PI disposition:** UNRESOLVED.
19. **Action:** DISCLOSE as project state.
20. **Reviewer-response sentence:** “Three AI red teams found no major defect, but independent-human proof/source verification remains pending and receives zero credit here.”

## A0-I19 — Explicit numerical instantiation of every generic upper constant

1. **Unified issue ID:** A0-I19.
2. **Proposed by:** M as an unconfirmed/expository follow-up, not an issue.
3. **Original severity:** none.
4. **Exact PDF/TeX locator:** Appendix B generic constants and dependency order.
5. **Claim/definition/proof step:** existence of fixed-`rho` finite constants.
6. **Reviewer evidence:** M checked compatibility/no circular dependence but did not produce one numerical tuple.
7. **Other independent check:** G/S found no constant contradiction; prior R1 certification records dependency order.
8. **Reviewer disagreement:** none.
9. **Headline-theorem impact:** none for an up-to-constants theorem.
10. **Novelty impact:** none.
11. **ICLR-significance impact:** none.
12. **Actually satisfied in Candidate-C3:** sufficient existential ordering is present; a numerical tuple is not claimed.
13. **Minimum repair:** none.
14. **Changes model/theorem:** no.
15. **New mathematics needed:** no.
16. **New literature needed:** no.
17. **Nine-page main-text cost:** zero.
18. **PI disposition:** FALSE POSITIVE as a required obligation.
19. **Action:** NO ACTION.
20. **Reviewer-response sentence:** “The theorem is up to fixed-tuple constants; the proof records a finite compatible choice order, so no universal numerical tuple is required.”

## Disposition summary

- **Confirmed local/positioning fixes:** A0-I01, I03, I04, I06, I10, I14.
- **Confirmed future packaging improvement:** A0-I02.
- **Irreducible scope limitations requiring honest disclosure:** A0-I05, I07–I13.
- **Already satisfied attribution/nonclaim boundaries:** A0-I15, I16, I19.
- **Unresolved but nonblocking external gates:** A0-I17, I18.
- **Blocking correctness defects:** none.
- **Direct or routine prior-work collisions:** none on the checked primary theorem fields.
