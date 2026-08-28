> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# Reviewer D — ICLR Relevance, Readability, and Main-Text Sufficiency

Role: broad ICLR domain reviewer.  I first evaluated the main paper through
the references without relying on appendix proofs, then evaluated the full
21-page artifact.  This report does not use any prior project review or
another Mock-R0 report.

## Summary

This is a concise theoretical paper about how four public nuisance-learning
budgets determine the minimax error for estimating the coefficient in a
partially linear model.  Its main conceptual message is that an approximation
error on one nuisance couples to—and eventually saturates at—the stochastic
capacity of the other nuisance class.  The paper attributes the underlying
experiment and upper editing architecture and claims new credit for the two
oriented lower mechanisms and the resulting matching phase law.

The main text is readable and the rate diagram is effective, but a main-text
reader cannot verify the global theorem: the upper closure is a roadmap, and
the distinction between the new result and the two closest 2026 papers
requires careful reading of dense attribution prose.  Reading all appendices
substantially improves confidence in the lower mechanisms and boundary
coverage, yet the upper proof remains too abbreviated to remove the central
concern.  I score the main-text-only submission 4 and the full paper 5.

## Claimed contributions

1. A matching four-budget M1 minimax characterization.
2. Two finite lower families showing the necessity and saturation of the
   outcome-oriented and propensity-oriented terms.
3. A supporting Borel two-route estimator closing the upper side.
4. A phase-diagram message for nuisance-class design and undersmoothing.

## Strengths

- The one-line rate, two cutoffs, and four-cell table make the central idea
  accessible to readers outside semiparametric theory.
- The paper answers a clear scientific question: why the naive product of two
  total nuisance errors can be an inaccurate diagnostic when capacities are
  imbalanced.
- The lower-bound mechanism section gives enough raw structure in the main
  text to show that the result is not just rate algebra.
- Attribution is visible rather than buried.  The paper separates the
  inherited experiment/upper architecture from the claimed lower
  contribution.
- The limitations section is candid about known budgets, lack of adaptation,
  information-theoretic optimization, boundedness, and constant residual
  variance.
- The rendered artifact is professionally typeset, with no visual defect,
  unreadable table, or broken reference observed.

## Weaknesses

- The main text delegates every difficult upper-bound argument to the
  appendix.  Section 5 provides the programs and a proof roadmap, but no
  self-contained argument that the all-radii assumptions imply the two
  oracle inequalities.
- The abstract emphasizes a “complete minimax phase diagram” before naming the
  oracle nature of the inputs (known approximation budgets and M1
  representations).  These qualifiers appear later and materially narrow the
  scope.
- The practical/design message is conditional: the selector needs `a` and
  `b`, which are population approximation errors.  The paper proves neither
  adaptation nor efficient optimization.
- The contribution is close to recent work.  A broad ICLR reader may not see
  why two new lower terms are a paper-level advance unless the existing
  nonmatching bracket and an explicit regime where each new term is decisive
  are shown side by side in the main text.
- There are no empirical illustrations.  This is not intrinsically a flaw for
  a theory paper, but a tiny analytic/synthetic example showing a wrong model
  choice under the old proxy and the corrected choice under the phase law
  would strengthen the ML consequence.  It must not substitute for proof.

## Detailed correctness assessment

### Main-text-only assessment

The main text defines the model, public budgets, M1 convention, minimax risk,
phase law, raw lower-channel identity, both lower theorem statements, the
upper algorithms, and an algebraic proof roadmap.  It does not prove the
nonstandard route-specific oracle inequalities.  Since the full matching law
depends on those inequalities, a reader who follows the venue's allowance not
to read appendices cannot independently assess the headline theorem.

The public-input minimax definition also remains ambiguous in the main text:
the class pair is an input to the learner, but the displayed risk is a
supremum over a union of laws.  The intended tagged experiment is
understandable, but not formalized.

**Main-text-only verdict:** coherent and interesting, but not sufficient to
support acceptance of the complete theorem.

### Full-paper assessment

The appendices materially improve the paper.  They give raw lower masses,
finite-mixture divergence calculations, budget membership, small-sample and
zero-budget branches, algebraic regime closure, Borel selection, and a
constant dependency graph.  These additions answer most questions about the
two new lower mechanisms and edge cases.

The upper appendices, however, often move from a high-level concentration or
objective-comparison template directly to the rate-determining inequality.
For a general class theorem, the omitted uniformity, conditioning, and
absorption details are not routine enough to leave implicit.  Thus the full
paper raises confidence but does not fully cure the proof-sufficiency issue.

**Full-paper verdict:** no obvious false formula found, but a major proof
revision is needed before the central theorem is review-ready.

## Novelty assessment

The paper's attribution makes the claimed residual credible: the new content
is a matching lower completion and phase interpretation, not the model or
editing algorithm.  That is potentially sufficient for a theory paper, but it
is a narrow contribution beside very recent work.  The main text would benefit
from one explicit “known lower / known upper / new closure” display with exact
theorem citations.

## Significance / ICLR relevance

The problem is relevant to ML because modern nuisance estimates are often
produced by classes whose approximation and stochastic difficulties are
imbalanced.  A sharp oracle phase law could influence class selection and
undersmoothing principles.  The result is nonetheless closer to theoretical
statistics than to an executable ML method.  ICLR relevance is defensible but
not overwhelming, and depends on the theorem being fully certified.

## Clarity / presentation

The prose, notation, figure, and tables are generally strong.  The lower
construction is dense but navigable.  The largest clarity issue is proof
compression, followed by the tagged-public-input quantifier.  The 21-page PDF
has consistent typography and no visible layout failure.

## Assumption realism

Boundedness and overlap-like residual variance are standard technical choices.
Constant conditional variance and known approximation budgets are more
restrictive.  M1 countable representations are a reasonable measurability
device but do not imply computational tractability.  The paper states these
limitations; the abstract and contribution claims should foreground them.

## Questions for authors

1. Can the main text include an exact three-line bracket comparison:
   inherited lower, closest known upper, and the new matching lower?
2. Can the public class representation be made part of a formally tagged
   sample/decision space in the definition of minimax risk?
3. Can the appendix expand the derivations of the localized master event and
   equations C.20/C.27 so that every random dependency and absorbed term is
   visible?
4. Which concrete budget regimes make O or P dominate the inherited terms?
   Showing two numeric exponent examples in the main text would clarify
   significance without requiring an experiment.
5. How should readers interpret the design advice when approximation budgets
   are unknown and adaptation is outside scope?

## Reject-level flaw search

- Main-text-only reject-level gap: **yes**—the headline upper theorem is not
  supported by a self-contained argument accessible without the appendix.
- Full-paper reject-level gap: **yes, but plausibly repairable**—the upper
  proof remains too compressed for independent certification.
- Direct theorem contradiction: **not identified**.
- Direct novelty collision: **not identified from the cited/current sources**.
- ICLR relevance deficit: **borderline, not independently fatal**.

## Strongest reason to reject

Even after reading the appendices, the proof of the general upper closure is
not detailed enough to validate the paper's strongest claim, while the
remaining contribution is narrow and depends on an oracle-budget experiment.

## Strongest reason to accept

The paper gives a clean, interpretable matching boundary for an active
black-box semiparametric question and supports its new direction-sensitive
terms with explicit finite hard families.

## Official overall score

- **Main-text-only: 4 — okay, but not good enough for acceptance.**
- **Full paper: 5 — marginally below the acceptance threshold.**

The report's controlling overall score is **5** because I did read the full
paper before finalizing the recommendation.

## Official confidence score

**3 — fairly confident.**  I am comfortable with the ICLR relevance and
presentation assessment but leave room for a specialist to validate the
compressed empirical-process proof.

## Ethics

No human-subject, privacy, dataset, or societal-harm concern is apparent.  The
work is theoretical.  Any actual submission of LM-assisted review text would
require compliance with the venue's reviewer AI policy.

## Precise evidence locations

- Abstract and Introduction: headline, motivation, rate, and contribution
  hierarchy.
- Section 2 and Definition 2.1: public inputs, M1 convention, and minimax
  risk.
- Section 3, Table 1, Figure 1: phase law and interpretation.
- Section 4 and Appendices D–F: lower mechanisms and assembly.
- Section 5 and Appendices C.1–C.2: upper programs and proof chain.
- Section 6 and Table 2: attribution and closest-work comparison.
- Section 7 and Appendix A.5: scope limitations.
- Appendix I: measurability, constants, reproducibility, and boundaries.

## What was not independently verified

- I did not recreate the omitted upper-bound derivations.
- I did not test a software implementation; the paper claims no efficient
  implementation or empirical evidence.
- I did not certify novelty beyond the current primary sources examined.
- I did not inspect any prior project reviewer report, prior AC synthesis, or
  author-side claim ledger.

