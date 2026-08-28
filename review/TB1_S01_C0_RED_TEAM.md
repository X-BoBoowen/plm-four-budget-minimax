> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# TB1-S01-C0 Adversarial Novelty and Paper-Floor Review

## Executive Reviewer-2 sentence

> The proposed boundary is not yet a theorem statement: after the only allowed
> edit `rho<2 -> rho=2`, the source's admissible-gradient-cap condition contains
> `1/(2-rho)=1/0`, so neither the positive theorem nor “parameters allowed by
> the source theorem” in the negative branch has a defined quantifier.

This objection is fatal under the frozen C0 rules and cannot be answered by
saying that the function class itself is meaningful.

## 1. Source-semantics attacks

1. **Undefined parameter predicate.** Theorem 4.1 explicitly requires
   `G >= (C1 Delta1 Lrho)^(1/(2-rho))`. At `rho=2` this is not a real-valued
   lower bound. Every later choice (`r,L,beta,eta,T`) depends on `G`.
2. **No canonical limiting repair.** As `rho` approaches 2 from below, the
   power tends to zero, one, or infinity depending on whether the base is
   below, equal to, or above one. A limit convention therefore changes the
   theorem by imposing a hidden regime split.
3. **Hidden small-gap repair.** Lemma E.5 needs
   `(1-24 Delta1 L2)G^2 >= 18 Delta1 L0`. A finite `G` from the same route
   requires a small-gap restriction. Adding it violates the frozen
   “change only the exponent” rule.
4. **Unknown-bound repair.** Replacing the explicit `G` formula by the
   realized maximum gradient makes the theorem circular and gives the learner
   unavailable trajectory information. This is expressly disallowed.
5. **Endpoint issue in the source.** The displayed non-strict lower bounds on
   momentum weights include values at which bias correction or `T` is
   undefined. A charitable positive-weight reading is possible for the
   published theorem, but it reinforces that exact parameter semantics must
   be fixed before a boundary probe.

## 2. Collision attacks

- **GD/SGD criticality is already known.** NeurIPS 2023 Theorem 5.4 gives a
  sharp-looking exponential obstruction at `rho=2` for constant-step GD and,
  by deterministic reduction, SGD. A future Adam result must genuinely use
  momentum/coordinatewise normalization; a generic critical-growth
  restatement would be optimizer-specific transplantation below the paper
  floor.
- **Subcritical Adam literature is crowded.** Hong--Lin (`q<2`), RR-Adam under
  `(L0,L1)`, coordinatewise `(L0,L1)` Adam/RMSProp, and later
  generalized-smooth analyses already establish multiple positive regimes.
  Merely replacing an exponent in their bookkeeping would not be a distinct
  contribution.
- **A 2026 Adam result exists under another non-uniform geometry.** Vaswani et
  al. prove deterministic Adam rates when curvature is controlled by function
  value and a global Łojasiewicz relation. It does not collide with the frozen
  class, but it raises the bar: any repair must explain why critical
  gradient-dependent curvature adds a new ML message beyond that structured
  regime.

No direct/equivalent same-interface collision was verified. That non-hit is
not a favorable novelty finding and cannot overcome the source-semantic kill.

## 3. Boundary-value attacks

### Is the function class artificial or empty?

No. The exact generalized-smoothness companion paper identifies logarithmic
and self-concordant critical examples and constructs the Theorem-5.4 hard GD
family. The fatal issue is not emptiness.

### Would a positive result be Adam-specific?

Potentially, but only under a newly stated theorem. A valid positive route
would need a mechanism by which the coordinatewise EMA denominator controls
quadratic curvature without a global sublevel-to-gradient inverse. C0 did not
prove such a mechanism exists, and the current frozen parameter statement
cannot express it.

### Would a one-dimensional negative result be informative?

Only if it separates critical curvature from classical Adam divergence. It
would have to certify the source update and admissible parameters and show
that failure is driven by the `rho=2` escape/self-normalization balance. The
frozen admissible-parameter set is undefined, so that comparison cannot be
made under TB1-S01 as written. A generic oscillation would likely reproduce
known Adam pathology and fail the ICLR floor.

### Do positive and negative branches share one bridge?

Conceptually they were intended to share critical trajectory
escape/self-normalization. Formally the shared bridge is not audit-ready:
the positive branch needs a replacement parameter quantifier, while the
negative branch needs a defined adversarial parameter regime. Those are
formulation obligations before a proof kernel, not certificates of one
bounded kernel.

## 4. Paper-floor verdict

The strongest imaginable *reformulated* result could be meaningful: a sharp
Adam-versus-GD critical boundary under the same native input model would have
clear optimization relevance. That hypothetical does not save the current
Object. Under the frozen statement, Reviewer 2 can reject it before reviewing
proof novelty because there is no well-defined uniform theorem to prove or
falsify.

**Disposition:** terminal source-semantics kill. Do not design a proof probe.
Do not reinterpret this as evidence that no critical Adam theorem exists.

