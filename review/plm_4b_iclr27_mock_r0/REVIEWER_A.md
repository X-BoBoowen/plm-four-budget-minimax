> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# Reviewer A — Correctness and Proof Audit

Role: correctness/proof specialist.  This report was prepared from the
immutable Candidate-C0, its appendices, and primary theorem sources.  It does
not use any prior project review or another Mock-R0 report.

## Summary

The paper proposes a matching expected-absolute-error minimax rate for a
bounded partially linear model in which outcome and propensity learners each
have a public approximation and localized-complexity budget.  Relative to the
attributed anchored lower rate, the new claim adds two direction-sensitive
terms, `t(a∧t)` and `s(b∧s)`.  Two exact finite Walsh-mixture constructions
support their necessity, and a two-route calibrated estimator is intended to
give the matching upper bound.

I did not find a certified counterexample to the rate or an algebraic error in
the two new lower families.  However, the central upper closure is not proved
at a standard that lets me independently certify the theorem.  Several
nonstandard, uniform empirical-process and calibration implications are
compressed into one- or two-paragraph arguments.  These are not merely
constant bookkeeping: they carry the asserted generality over arbitrary M1
classes and the finite-sample route guarantees.  My recommendation is
marginal reject pending a major proof-completion revision.

## Claimed contributions

1. A complete four-budget M1 minimax phase law
   `n^{-1/2}+(a+s^2)(b+t^2)+(s∧t)^2+t(a∧t)+s(b∧s)`.
2. Two finite fuzzy-hypothesis lower families for the oriented O and P terms,
   including their saturation thresholds.
3. A data-defined Borel O/R selector and calibrated upper construction that
   closes the same rate without unknown nuisance truths or optimizer oracles.
4. An interpretation of the two cutoffs as opposing stochastic-capacity
   limits.

## Strengths

- The lower-bound channel is unusually explicit.  The raw binary masses,
  centered likelihood ratio, finite Gram/kernel calculation, mixture
  chi-square, budget certificates, and target separations are all displayed.
- I independently checked the PLM expansion behind both constructions.  In
  the O family the common `TY` interaction is `beta+pi*mu=Delta`; in the P
  family it is `pi*mu=Delta` under label zero and `beta=Delta` under label
  one.  The stated residual-variance values and nonnegativity margins are
  consistent with the constructions.
- The maximum-before-sum lower-bound assembly is logically appropriate for
  distinct class-pair experiments and avoids adding unrelated Bayes risks.
- The algebraic equivalence between the route envelope and the five-term rate
  is exhaustive over the budget-order cells.
- The paper explicitly handles small samples, zero budgets, nonattainment,
  clipping, unsafe routes, and its information-theoretic rather than
  computational scope.

## Weaknesses

- Lemma C.1 is the foundation for every upper step but its proof does not
  specify the exact indexed multiplier classes, the joint scalar/function
  process used by the initial `(beta,mu)` fit, or all conditional versions
  subsequently invoked.  “Repeating this finite list” does not establish the
  registered event as stated.
- Lemma C.2 reduces a joint nonconvex-looking empirical comparison to a
  curvature inequality and “the same multiplier and quadratic bounds.”  The
  scalar-treatment direction, cross term, approximation comparator, and
  uniformity over approximate ERM choices are not written out.
- The O and R calibration lemmas contain the paper's central nonstandard
  bridge.  Their proofs omit the quantitative objective comparisons and the
  full passage from the supremum objectives to the displayed calibration
  inequalities.  In the R branch, the two-sample centering, random fitted
  difference, fixed approximation remainder, denominator deviation, and
  dependence conditioning require a line-by-line proof.
- The oracle inequalities jump from those abbreviated lemmas to tail bounds
  (C.20 and C.27) without displaying the complete expansion and absorption of
  every term.  Because those tail bounds are essentially the sought upper
  theorem, the omission is substantive.
- The minimax notation alternates between a union over public class pairs and
  a theorem “for every fixed public pair.”  The law should be formally tagged
  with its public representation, or the class-pair-indexed experiment and
  estimator domain should be written explicitly.  The intended repair is
  apparent, but the current quantifiers are not literally clean.

## Detailed correctness assessment

### Lower chain

The O and P mass tables reproduce the displayed centered-channel form.  The
kernel formula follows by direct four-cell summation, and the Walsh-coordinate
orthogonality yields the stated mixture chi-square expression.  The selected
dictionary amplitudes make the localized finite-class bounds compatible with
the declared stochastic coordinates.  The small-`t`, small-`s`, and small-`n`
branches are dominated by the parametric term, so no missing lower regime was
identified.

The inherited `q+AB+M` statement is present in Theorem A.1 of arXiv:2606.06368
with the same four budget roles and expected absolute-error structure.  The
candidate's exact M1 tagging is not literally the notation of that source;
the transfer should be formalized rather than summarized as “the same
experiment.”  I see this as a repair obligation, not a demonstrated false
claim.

### Upper chain

The exact decompositions used by the O and R routes are algebraically
consistent.  In particular, expanding the R numerator with
`Y=m_0+beta_0 u+epsilon` and `T-hat pi=u-e_pi` gives the displayed C.22
identity.  The public selector and fallback budget algebra are also correct.

What remains uncertified is the high-probability bridge from the all-radii
Rademacher assumption to the complete event used by the fitted and edited
objects.  Three locations carry most of the risk:

1. **Localized event to joint initial fit (Appendix C.1, Lemmas C.1–C.2).**
   The manuscript gives a shell template for a difference class, but the
   joint class `gamma*T+f(X)` and its cross-process control are only named.
2. **R two-sample calibration and denominator (Appendix C.2, Lemma C.5).**
   The displayed conclusion requires simultaneous uniform bounds after
   conditioning on the second half and first-half covariates, plus an
   absolute denominator deviation.  The proof is a roadmap, not a derivation.
3. **Calibration to oracle tails (Appendix C.1 C.20 and Appendix C.2 C.27).**
   These inequalities are the rate-determining step; the paper lists their
   endpoints but omits the intermediate term table and absorptions.

I attacked the boundary cases `n<16`, zero approximation/stochastic budgets,
safe-cell caps, selector ties, all first-half treatments zero, and
label-dependent P-family residual variance.  The stated fallback/event logic
or distribution-specific variance convention addresses each of these.  No
boundary counterexample emerged.

## Novelty assessment

This report does not make the dedicated novelty determination.  At the level
needed for correctness, the paper openly attributes the four-budget
experiment, anchored lower terms, and O/R editing architecture.  The claimed
new mathematical objects are the two oriented lower mechanisms and their
matching completion.  I found no internal attribution contradiction.

## Significance / ICLR relevance

If correct, a sharp phase law for how approximation on one nuisance interacts
with capacity on the other is relevant to black-box nuisance learning,
semiparametric ML, and model-selection design.  The no-experiment format is
reasonable for a theorem paper, although the practical consequences are
limited by known public budgets and information-theoretic optimization.

## Clarity / presentation

The main paper communicates the rate and its two saturation transitions well.
The figure and regime table are useful.  The appendices are compact and
well-organized, but too compact at the exact places where an independent proof
check is needed.  The M1 convention is explained in prose but should be made
part of the formal sample/decision space.

## Assumption realism

The boundedness, constant conditional residual variance, known four budgets,
and countable public representations define a coherent but narrow oracle
experiment.  They are disclosed rather than hidden.  Known approximation
budgets and unrestricted Borel optimization substantially limit direct
algorithmic applicability, so the value is primarily a minimax diagnostic.

## Questions for authors

1. Can you state one master concentration lemma whose indexed classes include
   the joint scalar/function fit, both calibration objectives, all fixed
   comparators, and the denominator, and prove it without referring to
   consequences “below” as part of the event?
2. Can you provide the full term-by-term derivations of C.20 and C.27,
   including which sigma-field each random object is measurable with respect
   to and where each approximation term is absorbed?
3. Is the minimax sample point a tagged tuple
   `(public class representations, budgets, observations)`?  If so, please
   define that experiment explicitly and rewrite (6) and Theorem 5.1 with
   pair-indexed law sets.
4. Which exact assumptions of Gu et al.'s Theorem A.1 map to M1, and how is
   the difference between `sup_class inf_estimator` and the candidate's
   public-input decision rule resolved measurably?

## Reject-level flaw search

- Certified algebraic contradiction: **not found**.
- Certified exact-baseline counterexample: **not found**.
- Unresolved proof-completeness concern: **yes**.  The supporting upper half
  relies on several nonstandard lemmas that are currently proved only at
  roadmap level.
- Quantifier defect: **repairable but material**.  Public class pairs are
  described as learner inputs while the displayed supremum is over an
  untagged union of laws.

## Strongest reason to reject

The theorem's difficult upper half is not independently auditable from the
provided proof: the localized event, R calibration/denominator, and two final
oracle tail inequalities suppress exactly the uniformity and dependence
arguments on which the general M1 claim rests.

## Strongest reason to accept

The two new lower mechanisms are explicit, internally coherent, and support a
simple, potentially useful phase diagram whose directional saturation is not
visible from the previously stated anchored rate.

## Official overall score

**5 — marginally below the acceptance threshold.**

## Official confidence score

**4 — confident, but not absolutely certain.**

## Ethics

No human-subject, privacy, safety, or dataset concern is apparent.  This is a
theoretical paper with no empirical data.  Any use of this mock report in an
actual review process would have to follow the venue's reviewer AI-disclosure
policy.

## Precise evidence locations

- Main model, budgets, and minimax quantifiers: main-text Section 2, equations
  (2)–(8); Appendix A.1–A.5.
- Main rate and regimes: Theorem 3.1, equations (9)–(11), Table 1 and Figure 1.
- New lower constructions: Theorems 4.1–4.2, equations (19)–(24);
  Appendices D–E, especially (81)–(100).
- Lower assembly and inherited component: Section 4.4 and Appendix F,
  equations (101)–(103).
- Upper estimator: Section 5, equations (25)–(38).
- Upper proof points at issue: Appendix C.1 Lemmas C.1–C.3 and equations
  (39)–(60); Appendix C.2 Lemma C.5 and equations (61)–(73).
- Quantifier/measurability text: Definition 2.1, Appendix A.2–A.5, and
  Appendix I.2.

## What was not independently verified

- I did not reconstruct every proof in the external sources cited for the
  inherited anchored lower bound or for the editing lineage.
- I did not establish a new uniform empirical-process theorem to fill the
  omitted upper details.
- I did not execute numerical experiments; none are part of the candidate's
  evidence.
- I did not inspect any prior project reviewer report, prior AC synthesis, or
  author-side claim ledger.

