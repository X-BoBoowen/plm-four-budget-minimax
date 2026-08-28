> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# Shared Fact Base for Four Independent Reviews

Status: `FROZEN DESCRIPTIVE RECORD — NO REVIEW VERDICT`.

Freeze time: `2026-08-23T14:41:00+08:00`.

Authority: immutable Candidate-C0 PDF with SHA-256
`CB05F630FA87FDC57DE31DE886AECB4D5C1A9EAF0A797D300C2608A374C5367D`.

This file records only facts stated or displayed in Candidate-C0.  It does not
record whether a claim is correct, novel, significant, or sufficient for
acceptance.

## Model and access

- The paper studies the partially linear model
  `T = pi_0(X) + u` and `Y = beta_0 T + mu_0(X) + epsilon` using two
  independent sample halves of size `n` each.
- It assumes `E[u|X]=0`, `E[epsilon|X,T]=0`, bounded variables/functions, and
  a distribution-specific constant conditional treatment-residual variance
  `v` in a fixed interval `[v_-,v_+]`.
- Before observing data, the learner receives two public, bounded,
  countably represented M1 classes and four declared upper budgets
  `(a,s,b,t)` in `[0,1]^4`.
- Approximation budgets are population-L2 distances from `mu_0` and `pi_0`
  to the respective public classes.  Stochastic budgets are all-radii
  localized-Rademacher bounds for the public difference classes.
- The learner does not receive the nuisance truths, model-side collections,
  near-best population approximants, realized nuisance errors, or candidate
  risk.
- The target risk is expected absolute error for estimating `beta_0`; the
  theorem is explicitly restricted to the M1 measurable-class convention.

## Claimed characterization

With `q=n^{-1/2}`, `A=a+s^2`, `B=b+t^2`, `M=(s\wedge t)^2`,
`O=t(a\wedge t)`, and `P=s(b\wedge s)`, Theorem 3.1 claims, uniformly over
all integers `n>=1` and all four budgets,

`minimax risk \asymp q + AB + M + O + P`,

with constants depending only on the fixed regularity tuple.  The displayed
interpretation is that `O` changes from `at` to `t^2` at `a=t`, while `P`
changes from `bs` to `s^2` at `b=s`.

## Lower-bound components

- The paper attributes the anchored `q+AB+M` lower bound to Gu et al.
  (2026), Appendix A.1.
- It supplies two finite centered-binary-channel/Walsh-mixture families for
  the additional terms.
- The O family uses a singleton outcome class, a finite propensity dictionary,
  outcome approximation `a\wedge t`, and target separation proportional to
  `t(a\wedge t)`.
- The P family uses a finite outcome dictionary, a singleton propensity
  class, propensity approximation `(b\wedge s)/4`, and target separation
  proportional to `s(b\wedge s)`.
- The likelihood-mixture calculation is expressed through an exact kernel
  `K(c,d;c',d')` and a closed-form chi-square expression.  The lower bounds
  are combined by a maximum over three lower bounds on the same minimax
  quantity, followed by a constant-factor conversion to their sum.
- Small-sample, small-stochastic-budget, and zero-budget branches are stated
  separately.  Positive declared values of the unused stochastic coordinate
  are discussed as a thickening of the hard cells.

## Upper-bound components

- Two approximate empirical square-loss fits are constructed on the second
  half: a joint `(beta,mu)` fit and a propensity fit.
- The public selector compares `x=a+s` and `y=b+t`.  It routes to the O
  procedure if `x<=y` and the outcome stochastic radius is safe, to the R
  procedure if `y<x` and the propensity stochastic radius is safe, and to a
  clipped zero fallback otherwise.
- The O procedure optimizes normalized first-half weights against the outcome
  difference class and estimates `beta_0` from a weighted outcome residual.
- The R procedure edits a first-half vector through a two-sample propensity
  calibration objective and then uses a residual-on-residual ratio with a
  truncated denominator.
- The proof appendix states a shared localized empirical-process event,
  initial-fit bounds, one route-specific calibration lemma and oracle
  inequality for each branch, a fallback lemma, an algebraic envelope lemma,
  Borel approximate-minimizer constructions, and an acyclic symbolic constant
  graph.
- The estimator is information-theoretic/Borel; the paper expressly does not
  claim efficient optimization for general black-box representations or
  adaptation to unknown budgets.

## Attribution and scope stated by the paper

- The native four-budget experiment and anchored terms are attributed to Gu
  et al. (2026).
- The O/R editing architecture is attributed to Gu (2026), with no priority
  claim for that architecture.
- The paper assigns its primary contribution claim to the matching
  four-budget phase law and the two directional finite lower mechanisms.
- The manuscript contains no empirical study.  Its figures visualize the
  analytic saturation function, and it states that no private data, trained
  model, random numerical experiment, or unpublished oracle is evidence for
  the theorem.
- Explicit exclusions include unknown-budget adaptation, efficient
  optimization for general class representations, unbounded/nonseparable
  classes, heteroskedastic treatment-residual variance, and extensions beyond
  the bounded PLM experiment.

## Document structure and visible artifact facts

- The PDF has 21 pages: 10 pages of main paper/references followed by proof
  and audit appendices.
- The rendered PDF contains readable equations, tables, one two-panel phase
  figure, references, and appendices; no page is blank or visibly truncated.

