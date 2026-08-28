> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# Conceptual contribution and ICLR-significance stress test

## Transferability of the principle

“Directional budgets cannot always be compressed to two aggregate errors” is
a genuine principle **within access models that separately expose
approximation and stochastic difficulty and allow a choice of calibration
direction**.  Candidate's O/P rays prove that such compression loses minimax
information in one canonical PLM.  They do not prove a universal theorem for
all orthogonal scores, causal functionals or black-box learners.

O/P themselves remain PLM-specific rate terms.  What may transfer is the audit
question: when a debiasing procedure has two orientations, does misspecification
on one side interact with statistical resolution on the other in a way not
recoverable from aggregate L2 errors?  A general directional-calibration
theorem would be a new project, not an existing result of Candidate-C2.

## Effect on orthogonal-estimation understanding

The paper does not overturn Neyman orthogonality or the usual product remainder
for realized nuisance estimates.  It refines a different decision problem:
when nuisance estimators arise from public classes with separate approximation
and stochastic budgets, the minimax cost of selecting and calibrating them need
not be determined by two aggregate learner errors.  This is a real conceptual
change, but it must not be advertised as a refutation of all product-rate
theory.

## Design guidance and its limit

The theorem supports retaining approximation/stochastic decompositions long
enough to orient calibration toward the easier side.  In Candidate's model the
orientation uses declared budgets, not unobservable nuisance truths or realized
risk.  Exact budget knowledge is nevertheless idealized.  The result is thus a
benchmark that explains what information would be useful, not a practical
adaptive selection rule.

## Communities and venue fit

The natural audiences are learning theory, semiparametric/orthogonal ML,
causal-method theory (despite no causal claim), and statistical decision theory.
It is ICLR-relevant because its primitives are black-box ML classes, local
learning complexity and an estimator-orientation question, and because it
changes the theory of how learner errors propagate into a target.  It is also a
natural COLT or AoS paper; that overlap does not disqualify it from ICLR.

## Paper-floor judgment

The matching lower construction, unbounded order separation and explicit
minimax interface provide enough theory depth to offset the absence of
experiments, efficient optimization and adaptation at the **minimum acceptance
floor**.  Those omissions cap the score and prevent a strong-accept judgment;
they do not reduce the corrected theorem to a routine corollary.
