# G07-I01 versus the Null/Pivot Option

**Evaluation date:** 2026-08-09  
**Decision rule:** apply the frozen terminal gates before considering subjective
importance.  Prior investment is excluded.  Probability intervals are
calibrated research judgments, not theorem statements and not arithmetic score
components.

## Decision-relevant evidence

The reward-only cross-optimality rectangle remains an exact base case.  The new
population formalization makes the desired statement logically coherent, and
the coherent-selection rectangle would give an exact robust-selector
conversion.  However:

1. all three proof routes meet the same missing bridge from own-model
   feature-mean coverage to cross-model, policy-dependent transition terms;
2. the exact transition family `T_gamma` shows that cross policies can be
   entirely uncovered while each model has a covered global optimum;
3. no tuple-only polynomial-time optimization problem or separation oracle has
   been identified; and
4. the selector/ambiguity-diameter layer is already close to robust MDP,
   partial-identification and DEC/Ordec formulations, so it is not an adequate
   paper contribution without the missing bridge.

The absence of a certified counterexample is deliberately not used as positive
evidence.

## Option A — choose I01 for Formalization

### Calibrated feasibility

| Event | Central judgment | Plausible interval | Main reason |
|---|---:|---:|---|
| A coherent population rectangle of the proposed linear order is true | 0.18 | 0.06--0.35 | `T_gamma` is consistent with linear scaling, but no route controls transition mismatch from the frozen assumptions. |
| A tuple-only polynomial-time realization exists, conditional on some population inequality | 0.14 | 0.04--0.30 | membership in the promised compatible class uses unknown optima/occupancies; every current program hides a model, planning or occupancy oracle. |
| A complete result simultaneously preserves the exact baseline and clears the ICLR bar | 0.035 | 0.005--0.10 | the structural and computational obstacles are coupled, while the selector layer has strong prior-work neighbors. |

These events are strongly dependent, so the last row is a direct joint judgment,
not a product of the first two.  Its lower endpoint is far below the frozen
selection threshold of `0.20`.

### Research content required

The minimum successful program needs three genuinely new components:

1. a cross-model one-sided Bellman/telescoping inequality that controls
   transition mismatch using only each optimum's own feature mean;
2. an observable finite-dimensional surrogate for the globally coherent
   selection problem, with a proof that it does not strengthen coverage or
   completeness; and
3. a polynomial separation/optimization routine whose inputs are only tuples,
   features and numerical tolerances.

This is not one difficult lemma followed by routine formalization.  It is a new
structural theorem plus a new algorithmic representation theorem.

### Failure value and paper floor

- A sharp failure of the transition lemma could inform lower-bound design, but
  it does not quickly yield I02: `T_gamma` has exact certificates and only
  linear separation, while `U_gamma` loses covered optimality.
- The current reward-only identity is too narrow for an ICLR theory paper.
- A conditional information-theoretic robust-diameter statement is also below
  the frozen bar because compatible-set optimization and membership remain
  unavailable and the decision layer has known antecedents.
- Therefore the weakest credible output of continued investment is a technical
  note or negative diagnostic, not a defensible full-paper fallback.

### If resources nevertheless continued: first three obligations

1. **Transition obligation:** prove or refute the exact Cross-Model One-Sided
   Telescoping Lemma on a finite two-stage transition subclass containing
   `T_gamma`, without evaluating an uncovered cross policy under a coverage
   norm.
2. **Coherence obligation:** prove that pairwise compatible optimum choices can
   be replaced by one globally coherent selector with the stated rectangle
   order, including nonunique optima.
3. **Computability obligation:** exhibit an explicit polynomial-size convex
   feasible region and tuple-computable separation oracle, or prove an oracle
   reduction to an interface already granted by the frozen baseline.

The ordering is strict: a computational program is premature before the first
two structural obligations survive.

## Option B — park G07 and return to Research Frontier Mapping

### Expected research value

The null option is not “do nothing.”  It reallocates the next formalization
budget to a new frontier scan whose admission criteria can require, at
generation time, both an observable primitive and one decisive theorem
obligation.  It avoids spending a full proof cycle on a program where:

- the key promise class is not learner-testable;
- all three mathematical routes fail at the same transition/occupancy bridge;
- the structural and polynomial-time claims require separate breakthroughs;
- the readily formalized selector layer is already conceptually crowded; and
- even a clean negative transition probe does not automatically deliver the
  parked square-root lower branch.

The importance of the anchor question is high, but it does not compensate for
the conjunction of low feasibility, weak fallback value and a lower-confidence
joint-success estimate below the frozen terminal gate.

### What would justify abandoning the null option later

I01 should be reconsidered only after external or newly generated evidence
provides both:

1. a transition-ambiguous lemma strictly beyond the reward/common-dynamics base
   case that uses no cross-policy coverage; and
2. a finite, tuple-defined optimization interface with no hidden planning,
   occupancy or compatible-model membership oracle.

An additional failed counterexample search, a cleaner information-theoretic
definition, or the fact that G07 has already received substantial work would
not meet that threshold.

## Investment verdict

On a prospective basis, Option B dominates.  I01 is not mathematically refuted,
but the present evidence is not strong enough for a rational PI to stop looking
for other directions.  The correct allocation is therefore to park I01 and
restart Frontier Mapping, preserving the exact families and formalization as
re-entry tests rather than committing the project to Formalization.
