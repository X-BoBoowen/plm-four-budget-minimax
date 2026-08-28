> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# Reviewer 3 — ICLR Context, Coverage, and Readability

## Context audit

The M0 bibliography was too thin for an ICLR audience: six current sources
had to carry the PLM, semiparametric, empirical-process, lower-bound,
black-box, and learner-selection contexts simultaneously.  R1 now uses 19
claim-matched primary citations and covers all 11 required lineages.

The Related Work section is organized by mechanisms: partial
linearity/orthogonality, localized complexity, the native four-budget
experiment, editing, structure-agnostic lower theory, functional targeting,
and adjacent causal/linear-functional estimation.  It is not a chronological
paper list.  The Introduction now tells an ML reader why class approximation
and class learnability are distinct design coordinates.

## Readability strengths

- The title and abstract foreground the phase phenomenon rather than the
  supporting algorithm.
- The contribution hierarchy is explicit.
- Known budgets are separated from adaptive learner selection.
- M1 is bounded without pretending that all familiar class names satisfy it.
- The prior-work table makes native interfaces visible.

## Adversarial objections

- The prior-work table is dense and typographically small.  It remains within
  margins and is legible in the full master, but a nine-page version should
  either redesign it or move it to an appendix; shrinking it further would be
  unacceptable.
- The paper remains specialized.  A distilled Introduction will need to keep
  one concrete positive-thickness exponent example so that the saturation is
  visibly more than algebra.
- The bibliography contains one noncritical metadata warning: the checked
  AISTATS/OpenReview record for Yu et al. has not exposed proceedings page
  numbers.  The R1 correctly omits rather than invents them.

## Verdict

`PASS FOR FULL-MASTER CONTEXT AND READABILITY.`  The literature no longer
appears sparse.  Compression is plausible if it preserves the mechanism
story, attribution boundary, and M1/known-budget limitations.
