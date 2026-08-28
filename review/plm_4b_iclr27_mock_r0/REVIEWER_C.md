> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# Reviewer C — Strongest Credible Rejection Case

Role: adversarial domain reviewer.  This report deliberately develops the
strongest defensible rejection case from the immutable Candidate-C0 and
primary sources.  It does not use any prior project review or another Mock-R0
report.

## Summary

The candidate claims a sharp four-budget minimax characterization for a
bounded partially linear model.  The claimed rate adds two oriented saturation
terms to an existing lower bracket and uses an attributed two-branch editing
architecture for the upper half.  The two new lower constructions are
concrete and appear plausible.  My rejection case is not that their displayed
finite algebra is obviously wrong.  It is that the paper asks the reader to
accept a much broader theorem than it actually proves in auditable detail.

The difficult uniform upper result over M1 class pairs is compressed into
several lemmas whose proofs are sketches.  In addition, the global minimax
experiment is not formally defined: the estimator is said to receive a public
class representation, while the displayed supremum ranges over an untagged
union of laws and the Borel construction is only shown after fixing a class
pair.  The remaining scientific payload is also narrow relative to the two
2026 Gu papers, because the experiment and branchwise upper shapes are already
there.  On an immutable submission I would reject and request a proof-complete,
quantifier-clean revision.

## Claimed contributions

1. A matching M1 minimax rate with five nonparametric components.
2. Two direction-specific fuzzy lower families yielding `t(a∧t)` and
   `s(b∧s)`.
3. An all-budget, all-sample-size upper closure using O/R calibration and a
   deterministic public selector.
4. A phase-diagram interpretation for nuisance approximation and opposing
   class capacity.

## Strengths

- The main rate is memorable and the two saturation transitions are easy to
  interpret.
- The finite lower constructions expose their masses, target separation,
  variance, complexity membership, and mixture-divergence calculations.
- The manuscript avoids obvious attribution inflation: the four-budget
  experiment, anchored lower terms, and TAME architecture are credited.
- The scope limitations—known budgets, Borel rather than efficient
  optimization, boundedness, constant conditional treatment variance, and M1
  separability—are disclosed.
- The PDF is compact, readable, and free of unnecessary experiments.

## Weaknesses

### 1. The global decision problem is not formally closed

Definition 2.1 defines `P_M1(a,s,b,t)` as a union over public class pairs and
laws, then places one Borel estimator before that union.  Elsewhere the learner
receives the public class representations and Theorem 5.1 is phrased “for
every fixed public M1 class pair.”  A probability law on `(X,T,Y)` does not
itself encode which class pair is presented to the learner, and the paper does
not define a standard Borel space of class codes with a joint evaluation map
across class pairs.  Per-class measurability does not automatically construct
one Borel decision rule on an uncountable union of representation spaces.

This is not harmless notation because changing the order to
`sup_class inf_estimator` or tagging the observation with a public class code
changes what must be shown.  The intended public-oracle experiment is
recoverable, but it is not the displayed minimax object.

### 2. The upper proof is a dependency list, not a complete proof

Lemma C.1 asserts all multiplier, quadratic, conditional-noise,
fixed-comparator, denominator, and initial-fit controls inside one event.  Its
proof demonstrates only a generic shell calculation.  Lemma C.2 then invokes
“the same” bounds for a joint class involving a free scalar treatment
direction.  Lemmas C.3 and C.5 compress the adversarial calibration objectives
to their final inequalities, and Theorems C.4 and C.6 compress the entire
remainder calculation to C.20 and C.27.

The omitted pieces are exactly where data dependence, two-sample conditioning,
non-star-shaped classes, approximation comparators, and random denominators
interact.  The paper cannot rely solely on the nearby TAME source because it
claims a stronger all-`n`, all-budget M1 theorem and presents the source only
as an architectural attribution, not as a formal theorem reduction.

### 3. The contribution may fall below the ICLR floor after attribution

The new result is a matching lower completion of a very recent bracket.  The
upper architecture is attributed, no efficient implementation is claimed,
the budgets are known oracle inputs, and the new phase-law terms can be hidden
by the common-capacity term in the one-learner regime.  An Area Chair could
reasonably see this as a technically elegant appendix-gap closure rather than
a broad ML-theory advance.

### 4. “Positive thickness” overstates robustness

The unused class remains a singleton with actual stochastic complexity zero;
only its declared upper budget is made positive.  Thus the construction is
inside a positive declared-budget cell but does not show persistence under a
genuinely positive-capacity perturbation of that class.

## Detailed correctness assessment

I checked the raw O/P parameterizations against the binary PLM factorization.
Their common interaction coefficient, target separation, and conditional
residual variances are consistent.  I also checked that the small-parameter
branches are bounded by the anchored parametric term and that the lower bounds
are combined via a maximum rather than by adding Bayes risks.  I therefore do
not assert a counterexample to the lower mechanisms.

The main unresolved implication is the upper theorem.  A proof-complete
version must establish, on one explicitly defined event, at least:

1. uniform local multiplier/quadratic control for both public difference
   classes and the joint scalar/function fit;
2. measurable approximate ERM bounds for all selected fits;
3. the O objective comparison and norm/calibration inequalities with every
   tolerance and cap;
4. the R two-sample calibration after conditioning on exactly the sigma-field
   that makes the optimized vector fixed;
5. denominator control when approximation error is not small;
6. the complete term ledgers yielding C.20 and C.27; and
7. a universal Borel decision rule for the actual tagged public-input space.

The candidate names these obligations but does not discharge them in enough
detail to rule out a hidden first-order term or a failed uniformity step.

## Novelty assessment

The two closest primary works already contain the four-budget experiment or
the two-learner editing upper architecture.  The candidate's lower mechanisms
appear different from their stated lower theorems, so I do not claim direct
collision.  The novelty is nevertheless concentrated in closing one recent
residual bracket.  Without a complete upper proof and a sharper formal
non-reduction from general structure-agnostic lower theorems, the paper does
not yet establish that this closure is both correct and nonroutine.

## Significance / ICLR relevance

The qualitative message—capacity on the opposite nuisance can cap the value
of improving approximation—is relevant.  But the theorem is conditional on
known approximation budgets, countable public representations, bounded
variables, constant conditional treatment-residual variance, and
information-theoretic optimization.  No adaptive, computational, or empirical
result demonstrates that the new cutoffs alter a realizable learning
pipeline.  This makes the ICLR significance case borderline.

## Clarity / presentation

The main text is clear and the rate diagram is effective.  The proof appendix
is too terse for the strength of the theorem.  Terms such as “same
experiment,” “same multiplier bounds,” “combine to give,” and “direct
expansion controls” repeatedly replace the exact logical links that a proof
auditor needs.

## Assumption realism

Known approximation errors are generally not observable, and optimizing over
arbitrary represented difference classes may be computationally intractable.
These are acceptable for an oracle minimax theorem only if the paper is
positioned as a structural limit result.  They substantially weaken any
prescriptive claim about model selection in ordinary black-box ML workflows.

## Questions for authors

1. What is the exact measurable space on which the single estimator in (6)
   acts when the public class pair varies?  Is the class code part of every
   observation in the experiment?
2. Please derive C.20 and C.27 line by line and identify the controlling
   concentration inequality for every random term.
3. Which theorem in the TAME paper can be imported verbatim, and which
   stronger finite-sample/M1 components are newly proved here?
4. Can the “positive thickness” claim be replaced by a witness with genuinely
   positive realized complexity on the unused side, or narrowed explicitly to
   declared-budget thickness?
5. What concrete decision can a practitioner make when `a` and `b` are
   unknown, given that the selector requires them?

## Reject-level flaw search

- Exact lower-family contradiction: **not found**.
- Exact upper-family counterexample: **not found**.
- Formal quantifier/measurability closure: **not established**.
- Complete proof of the nonstandard upper bridge: **not present**.
- Direct prior-work collision: **not established**.
- ICLR floor after attribution and oracle restrictions: **borderline to
  below**, depending on whether the proof is completed.

## Strongest reason to reject

The paper's headline is a global matching theorem, but the public-input
minimax object is not formally defined and the nonstandard upper proof omits
the central uniform/dependence derivations; the immutable candidate therefore
does not support its strongest claim at review time.

## Strongest reason to accept

The two explicit lower families plausibly isolate a real unequal-capacity
phenomenon and convert a known nonmatching bracket into a clean phase law.

## Official overall score

**4 — okay, but not good enough for acceptance in its current form.**

## Official confidence score

**4 — confident but not absolutely certain.**

## Ethics

No data, privacy, human-subject, or safety issue is present.  The principal
integrity question is accurate attribution, which the candidate generally
handles well.

## Precise evidence locations

- Public inputs and minimax order: Section 2.1–2.2, Definition 2.1 and equation
  (6); Appendix A.2–A.5.
- Main theorem: Section 3, Theorem 3.1.
- New lower families: Section 4.2–4.4; Appendices D–F.
- Upper construction: Section 5.1–5.3.
- Compressed proof links: Appendix C.1, Lemmas C.1–C.3 and Theorem C.4;
  Appendix C.2, Lemma C.5 and Theorem C.6.
- Borel implementation: Appendix I.2.
- Scope limitations: Section 7 and Appendix A.5.
- Closest-work attribution: Section 6 and Table 2.

## What was not independently verified

- I did not prove a counterexample to the proposed rate.
- I did not fill the missing empirical-process/calibration derivations.
- I did not certify unpublished-work priority.
- I did not inspect any prior project reviewer report, prior AC synthesis, or
  author-side claim ledger.

