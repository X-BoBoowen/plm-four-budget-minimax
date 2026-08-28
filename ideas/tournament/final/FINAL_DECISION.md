# Phase 3B Final Decision

## Terminal state

> **PARK I01 AND RETURN TO FRONTIER MAPPING**

**Decision date:** 2026-08-09  
**Protocol applied:** frozen Phase 3B protocol, SHA-256
`87C85D85B9827D83264136EBF7E136CADB3215A8562450242F8465D34D60E7EA`  
**Protocol amendments:** none.

## Frozen selection gates

| Gate | Evidence verdict |
|---|---|
| 1. population rectangle quantifiers are coherent | **PASS, conditional formulation only.** `K_C`, coherent optimum selection and the rectangle quantifiers can be defined without contradiction. |
| 2. a route passes the reward-only base case | **FAIL.** Route A stops at cross-policy transition mismatch; Route B needs an unknown occupancy body; Route C names the robust diameter but does not bound it. |
| 3. transition red team finds no certified counterexample | **PASS only in the literal negative sense.** `T_gamma` has a linear rectangle and `U_gamma` fails coverage; this pass gives no positive theorem evidence. |
| 4. robust-selector conversion | **PARTIAL.** The deterministic inequality is exact given a globally coherent rectangle, but existence/coherence at the desired order is part of the unproved claim. |
| 5. tuple-only polynomial-time skeleton | **FAIL.** Every concrete skeleton requires forbidden or unprovided model, planning, occupancy or off-support membership access. |
| 6. no material prior-work collision | **PASS WITH HIGH-RISK NEIGHBORS.** No assumption-preserving theorem collision was found, but robust regret, compatible-world uncertainty and DEC/Ordec cover the selector layer. |
| 7. complete result reaches the ICLR bar | **FAIL at current evidence.** Only the missing transition inequality plus a computable realization would clear the bar. |
| 8. expected value exceeds the null option | **FAIL.** Direct joint-success judgment is `0.035` with interval `0.005--0.10`, below the frozen lower-confidence threshold `0.20`; null has better prospective value. |
| 9. strongest Reviewer 2 attack has a credible response | **FAIL.** The attack “reward-only identity plus a hidden cross-occupancy/planning oracle” remains unanswered. |
| 10. next proof obligations have a strict order | **PASS as a diagnostic.** Transition lemma, coherent selection, then computability; the first is not yet sufficiently supported to authorize Formalization. |

The selection conjunction fails multiple fatal gates.  The park state is used
instead of killing the idea because there is no certified exact-baseline
counterexample, no irreparable quantifier contradiction, no direct prior-work
coverage and no impossibility proof for all polynomial algorithms.

## Decisive mathematical evidence

The candidate population statement can be made precise as

\[
\rho_\times(\mathcal K_C)
\le c_0 B d^{3/2} H(H+C)\,\varepsilon_{BE},
\]

with a single globally coherent selection of covered optima.  This statement is
`SPECULATIVE — NOT PROVED`.  If it held, fixing one selected model would give a
single policy with worst-compatible-model regret at most the rectangle bound.
The conversion is sound; the premise is the unsolved science.

The exact rational transition family `T_gamma` sharpens the obstacle.  Each
compatible model has a covered global optimum and uniform IBE
`epsilon_BE=2 gamma`; the cross rectangle is `gamma=epsilon_BE/2` and common
policy minimax regret is `gamma/4`.  Yet the other model's optimal policy has
infinite data-span coverage.  Thus the family supports linear scaling but
invalidates any proof step that silently transfers own-model coverage to a
cross policy.  It is neither a theorem proof nor the square-root counterexample
needed to reactivate I02.

## Algorithmic evidence

The only currently coherent learner is an information-theoretic minimax
selector over `K_C`.  The set is not supplied to the learner: membership asks
whether a compatible model has a covered optimum, which itself requires its
unknown transitions, occupancy and planning.  Bellman-map and occupancy-LP
reformulations do not repair this; they replace the model oracle with an
off-support IBE or occupancy-body oracle.  Calling this a saddle-point problem
would therefore conceal rather than solve the computational obligation.

## Collision evidence

Robust MDP minimax regret, delphic compatible-world value variation, and
DEC/Ordec show that ambiguity-set decision and selector constructions are
established motifs.  No inspected primary source proves the frozen low-IBE
transition rectangle.  Hence novelty remains possible only at precisely the
unproved and currently noncomputable layer; negative search was not counted in
favor of selection.

## I02 status

No construction satisfies all of optimality, feature-mean coverage, uniform
IBE, observational equivalence, fixed scale and square-root separation.
`T_gamma` is fully certifiable but linear; `U_gamma` has zero IBE but fails
covered optimality.  I02 therefore remains `DEMOTE / PARK` and receives no
proof-audit pivot.

## Next Frontier Mapping bottleneck

The next scan must exclude, at generation time, directions whose key structural
promise is existential but not testable from the learner's information.  Each
candidate should expose:

1. an observable or explicitly oracle-granted primitive;
2. one finite decisive lemma before a full proof program;
3. a computational interface that is part of the original model, not added
   after the statistical theorem; and
4. a credible paper floor if the strongest conjecture fails.

The scan should especially avoid another program that simultaneously needs a
new cross-model identifiability inequality and a new representation theorem for
polynomial optimization.  The G07 formalization and exact families remain
archived as re-entry tests; this decision does not authorize a new mapping round
or Formalization within Phase 3B.
