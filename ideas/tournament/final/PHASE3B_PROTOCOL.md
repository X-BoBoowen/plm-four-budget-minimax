# G07 Phase 3B Final-Tournament Protocol

## Freeze Header

- Round: Phase 3B — Final Tournament, G07-I01 versus Null/Pivot
- Candidate: `G07-I01 — One-Sided Optimality Certificates`
- Competitor: `PARK G07 AND RETURN TO RESEARCH FRONTIER MAPPING`
- Non-finalist: G07-I02 remains `DEMOTE / PARK`
- Allowed terminal states:
  - `SELECT I01 FOR FORMALIZATION`
  - `PARK I01 AND RETURN TO FRONTIER MAPPING`
  - `KILL I01`
  - `PIVOT TO I02 PROOF AUDIT`
- Freeze rule: immutable when this file's SHA-256, freeze time, and
  pre-observation state are logged in `DECISION_LOG.md`.

## 1. Identity and Baseline

I01 retains the Phase 2 theorem identity: a randomized polynomial-time learner,
given only the anchor tuple input and known features, achieves a leading term
linear in the **unsquared uniform** `epsilon_BE` whenever the true model has at
least one unknown globally optimal policy with `C_{D,pi*}<=C`.

No selection evidence may use policy completeness, model/transition
realizability, all-action/state/policy coverage, exact `Q*` realizability,
known optimal information, a generative model, or a planning, occupancy, true
Bellman, confidence-membership, or state-enumeration oracle not implementable
from the frozen tuple input.

The common-dynamics, reward-only rectangle identity is a **base case**, not the
candidate population lemma and not evidence that transition ambiguity is
controlled.

## 2. Evidence Hierarchy

Decisions use the following descending hierarchy:

1. **CERTIFIED EXACT-BASELINE COUNTEREXAMPLE:** independent exact symbolic or
   certified-rational certificates for optimality, finite coverage, uniform IBE
   over the full parameter box, infinite-data observational equivalence,
   nonvanishing cross/minimax separation, and fixed/charged complexity.
2. **EXACT SYMBOLIC THEOREM OR OBSTRUCTION:** a quantified derivation valid for
   the declared class, including exact quantifier inconsistency, selector
   failure, or oracle necessity.
3. **CERTIFIED RATIONAL BOUND:** reproducible one-sided certificate whose scope
   is explicit.
4. **VERIFIED PRIMARY-SOURCE THEOREM MAPPING:** field-by-field match of learner
   information, error, coverage, comparator, conclusion, and complexity.
5. **COMPLETE FORMAL REDUCTION OBLIGATION:** all objects/quantifiers are defined
   and one nontrivial implication remains, but it is unproved.
6. **FLOATING-POINT OR HEURISTIC EVIDENCE:** diagnostic only.
7. **SEARCH NON-RESULT / NO WITNESS FOUND:** never positive theorem evidence.

Grid search is never exact. Rational inputs alone do not make continuous
optimization exact. A finite enumeration is exact only after a proof reducing
the continuum to finitely many policies, vertices, cells, or sign patterns.
Tool failure and timeout are not mathematical outcomes.

## 3. `SELECT I01 FOR FORMALIZATION`

Selection requires **all** of the following; no score or unique-finalist status
can compensate for one failure:

1. A population compatibility class and rectangle lemma have internally
   consistent quantifiers for the true-model existential covered optimum,
   candidate-model optima, cross evaluation, and nonunique ties.
2. The candidate lemma states explicit dependence with target structural order
   at most `O(B H^2 (1+C) epsilon_BE)` before statistical terms; any different
   horizon/coverage dependence must be derived and remain polynomial/natural.
3. At least one proof route crosses the transition-ambiguity step beyond the
   reward-only identity and reduces the remaining work to a concrete lemma not
   equivalent to the desired conclusion.
4. No certified exact-baseline counterexample or complete quantifier
   obstruction exists.
5. Pairwise cross-regret is converted by an exact inequality into one policy's
   robust regret over the relevant compatibility class, without assuming a
   common optimum.
6. A concrete polynomial-time skeleton specifies finite input encoding,
   variables, constraints, membership/separation implementation, tie handling,
   and runtime polynomial in `n,d,H,|A|,log(1/tau)` without a prohibited oracle.
7. No primary theorem subsumes the lemma/selector/algorithm under equal or
   weaker assumptions.
8. The result would retain the frozen ICLR bar and a reusable structural message
   beyond the anchor proof.
9. The lower endpoint of the documented joint probability interval for
   population lemma + selector + polynomial implementation + complete ICLR
   story is at least `0.20`.
10. I01 has qualitatively higher forward expected research value than null after
    ignoring sunk cost, including opportunity cost and time to the next decisive
    failure.
11. The strongest Reviewer 2 objection—transition ambiguity or hidden oracle—
    has a specific response grounded in Items 3, 5, and 6.
12. Three strictly ordered Formalization proof obligations can be stated.

Failure to find a counterexample is explicitly inadmissible under Items 3, 4,
or 9.

## 4. `PARK I01 AND RETURN TO FRONTIER MAPPING`

Apply this status when no exact theorem-level refutation is established, but at
least one selection conjunction is missing and the null option has higher or
non-dominated expected value.  Sufficient park conditions include:

- the only proved rectangle is the reward-only/common-dynamics base case;
- all three proof routes stop at the same unproved transition/occupancy
  implication;
- pairwise bounds lack a valid global selector conversion;
- the only selector or certificate requires unobserved occupancies, compatible
  transition models, state enumeration, or an unavailable oracle;
- polynomial implementation is only an aspiration;
- the joint ICLR-success interval has lower endpoint below `0.20` or is too
  weakly identified to justify concentrating the portfolio;
- the first decisive Formalization step would itself require a broad new
  research program rather than a bounded lemma.

Parking is not a claim that I01 is false. It releases active research allocation
and makes Frontier Mapping the next phase.

## 5. `KILL I01`

Apply only with hierarchy Level 1--4 evidence establishing at least one:

1. a certified exact-baseline counterexample to the claimed linear theorem;
2. an irreparable quantifier inconsistency in the theorem identity;
3. an exact argument that any polynomial-time realization necessarily requires
   a frozen-forbidden assumption/oracle;
4. a primary theorem directly subsumes the material contribution;
5. every logically valid result under the original ID is demonstrably below the
   frozen ICLR bar.

A failed route, incomplete algorithm, or low subjective probability alone
causes parking, not killing.

## 6. `PIVOT TO I02 PROOF AUDIT`

This is permitted only if a single construction has independent certificates
for all of:

1. bounded valid finite-horizon MDP and anchor tuple law;
2. globally optimal comparator;
3. `C_{D,pi*}=O(1)` in its true model;
4. full-parameter-box uniform `epsilon_BE`;
5. infinite-data observational equivalence across models;
6. `Omega(sqrt(epsilon_BE))` common-policy/minimax separation;
7. `H,d,|A|` constant or explicitly charged independent of the exponent;
8. only a bounded proof audit remains.

Anything less leaves I02 parked and cannot rescue G07 from the null option.

## 7. Required Population/Quantifier Gates

The compatibility class must distinguish the true-model promise from a
learner-constructible outer class.  The audit must explicitly decide whether
candidate models are restricted to covered-optimum models and whether such a
restriction is observable.  It must also specify:

- model-relative versus true-model-relative coverage;
- all/exists/infimum quantifiers over covered optimal policies;
- cross-model policy evaluation without cross coverage;
- harmless ties and empty covered-optimum sets;
- the exact inequality from pairwise rectangle diameter to global minimax
  regret.

Silently replacing an existential true-model promise by a universal promise on
all compatible models is theorem drift and blocks selection.

## 8. Required Proof-Route Gate

Routes A (Bellman telescoping), B (occupancy LP/primal--dual), and C (robust
decision/minimax) are genuinely distinct only if their core identities and
required new lemmas differ. Each must reach its first unavoidable mathematical
implication. If all require control of model-dependent off-support occupancy
terms using only own-model feature-mean coverage, this shared obstruction is
strong park evidence.

## 9. Required Transition Red Team

All eight PI construction classes must report construction, optimality,
coverage, uniform IBE, observation, rectangle, minimax common-policy regret,
scaling, evidence label, and first failed constraint. A construction is not a
counterexample candidate until every field is independently certified.

## 10. Required Algorithm Gate

An acceptable skeleton must use only finite tuple/feature data and ordinary
finite arithmetic/convex optimization with an implementable separation or
membership oracle. “Solve a saddle point,” “optimize over compatible MDPs,” or
“enumerate policies/states” is not an algorithm. If only an
information-theoretic robust selector survives, I01 is below its frozen bar and
cannot be selected.

## 11. Null-Option Standard

The null option is evaluated prospectively, without credit for work already
spent on G07. Compare:

- probability and conditional value of a complete exact-setting ICLR result;
- time to the next decisive test;
- number and depth of independent missing lemmas;
- probability that the weakest likely result remains publishable;
- anchor-specific and hidden-oracle risks;
- option value of scanning current theory frontiers with the now-refined audit
  machinery;
- dead ends avoided by releasing G07.

Null wins if I01 lacks a route past transition ambiguity or a real polynomial
algorithm, or if joint success cannot clear the `0.20` lower-confidence gate.
Prior investment is never an argument for I01.

## 12. Collision Standard

Search only the new objects named by the PI. A collision requires a verified
theorem matching the error convention, model/data information, coverage,
optimal-comparator quantifiers, selector conclusion, and computational claim.
Similar language or a robust-MDP coefficient under model access is not enough;
conversely, renaming an existing decision coefficient is fatal to novelty.

## 13. Amendment Discipline

After freeze, this file is never overwritten. A necessary correction is
append-only under `AMENDMENT`, with reason, ISO-8601 time, whether any derivation,
countermodel, or new search result had been observed, and a new SHA-256 recorded
both here and in `DECISION_LOG.md`. No amendment may weaken a gate or rescue a
candidate after observing adverse evidence.
