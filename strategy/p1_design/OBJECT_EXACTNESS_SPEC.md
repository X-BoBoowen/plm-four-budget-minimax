# Prospective Object Exactness Specification

## Purpose

This patch defines what a future parent Object must make exact before any uncertainty slate is generated. Exactness means unambiguous scientific typing and access, not constant-size reduction and not advance possession of a probe certificate.

## Six distinct dimension/scope statuses

| Status | Definition | Legal at Object layer? | Consequence |
|---|---|---|---|
| Exact type/domain/codomain | Every mathematical object has a declared type; inputs range over a named domain; outputs/targets lie in a named codomain; maps have compatible dimensions | Required | Missing or inconsistent declarations are fatal |
| Symbolic scalable dimension | A named variable such as `k,n,d,T,H,|A|` has a declared range and appears consistently in types, quantifiers, asymptotics, and cost | Yes | It remains a legitimate theorem axis; it is not a defect merely because no bounded route exhausts it |
| Fixed constant dimension | A dimension is prospectively fixed to an explicit constant as part of the native problem or an explicitly local object | Yes | Exact within that scope; no extrapolation beyond it |
| Unspecified dimension | Cardinality/shape is needed for types or quantifiers but is neither fixed nor declared symbolic | No | `EXACT-OBJECT FAILURE — UNSPECIFIED DIMENSION` |
| Local restriction | A prospectively declared subset/special case used for one local question or later route, with its relation to the native parent and forbidden lift stated | Conditionally | Legal only if it does not replace or misstate the parent target |
| Hidden theorem requirement | A restriction is treated as representative/exhaustive only if an unproved reduction, finite-support principle, rationalization, discretization, or lift holds | No as an exactness claim | Record the missing theorem; do not call the restriction exact for the parent |

## Required Object-layer exactness

A future Object must freeze all of the following before descriptor generation:

1. **Native ML problem:** task, actors, environment/model/data-generating elements, and why the object is native rather than manufactured.
2. **Observed information:** exact learner/model transcript, including timing, randomization, feedback, and sample/query access.
3. **Explicitly unavailable information:** labels, optimum, comparator, hidden state, oracle, simulator, planner, occupancy, sweep, or any other inaccessible primitive.
4. **Target:** exact output or performance object, its codomain/metric, and whether the target is decision, prediction, estimation, control, identification, or impossibility.
5. **Interaction order:** order of data generation, learner actions, adversary/environment choices, observations, and evaluation.
6. **Dimensions:** every shape/cardinality marked either fixed constant or symbolic scalable, with declared range and dependency.
7. **Quantifier order:** all universal/existential/probabilistic quantifiers over instances, algorithms, scales, randomness, accuracy, and confidence.
8. **Asymptotic axes:** which variables tend to a limit, which remain fixed, uniformity order, and which statements are finite-sample/finite-time.
9. **Computational model:** actual input encoding and allowed operations/oracles; cost variables and whether claims are information-theoretic or computational.
10. **Object exactness label:** a field-by-field declaration that no type, access, dimension, quantifier, or target contradiction remains.

The Object layer need not freeze a theorem name, a bounded proof route, a falsifier implementation, constant values for every scalable dimension, a finite exhaustive reduction, or a complete positive/negative probe certificate.

## Formal compatibility checks

For each map `f : X -> Y`, the card must determine `X` and `Y`; for every random object, its measurable/sample space and conditioning information must be clear at the level needed by the target; for every tensor/matrix/vector, its shape must be fixed or a formula in declared scalable dimensions. Every learner input must be a function of the native transcript. Every target comparison must share a declared metric and evaluation law.

| Check | Pass condition | Fatal example |
|---|---|---|
| Type | All expressions are well-typed | Applying a policy value map to an undeclared model object |
| Domain | Candidate instances/worlds have an explicit admissible set | “Any finite menu” with no definition of action or probability objects |
| Codomain | Target and separations are comparable | Comparing a distribution and a scalar without a metric/map |
| Dimension | Each dimension is fixed or declared scalable | Menu size affects the transcript but appears nowhere in the card |
| Quantifier | Order is explicit and consistent with target | Switching `exists instance for all T` to `for all T exists instance` |
| Access | Every used primitive is observed or explicitly granted | A descriptor later needs an optimum or simulator absent from the transcript |
| Interaction | Timing prevents anticipatory information | Adversary choice is implicitly made after seeing hidden learner randomness |
| Asymptotic | Limits and uniformity are named | Writing `o(1)` without its variable or fixed parameters |
| Compute | Input encoding and charged operations are named | Calling planning/free state enumeration without declaring an oracle |

## Local restrictions and positive-only routes

A local restriction is legal only when all four statements are frozen before observation:

1. it is a subset or consequence of the exact parent domain;
2. a positive certificate within it has a stated valid implication for the parent uncertainty;
3. a non-hit or route failure has no broader consequence unless exhaustiveness is independently proved; and
4. success/failure cannot trigger a post-result expansion or claim switch.

Examples of legal prospective scope include one fixed finite special case that can witness a global existential, or one exact representative family whose remaining lift is explicitly unresolved. Examples of hidden theorem requirements include treating a rational grid as all real probabilities, treating a constant-size family as all scalable dimensions, or treating an observed finite sample as an occupancy polytope without a theorem.

## Constraint on uncertainty descriptors

Every descriptor must inherit the parent types, access, unavailable information, target, interaction order, dimensions, asymptotic axes, and computational model by parent ID/hash. It may select a strict local quantifier scope but may not:

- introduce a new observable, oracle, model class, target, evaluation law, or interaction order;
- convert a scalable dimension to a constant without labeling the restriction and its one-sided consequence;
- reverse quantifiers;
- rely on an unstated finite/rational/representative reduction;
- state a route/falsifier cap that purports to cover a larger domain than it actually covers.

Any such event is a descriptor fatal-screen failure, not an invitation to repair the parent.

## Prospective disposition language

- Exact and compatible: `OBJECT EXACT — DESCRIPTOR GENERATION MAY BE CONSIDERED`.
- Missing required declaration: `EXACT-OBJECT FAILURE — CLOSE BEFORE DESCRIPTOR SLATE`.
- Explicit scalable axis with unresolved bounded reduction: `OBJECT EXACT — GLOBAL REDUCTION UNRESOLVED`; this is not failure by itself.
- A scientifically exact parent with no legal strict descriptor: `NO DESCRIPTOR SLATE — PARK WITHOUT CREDIT`.

These are future process labels only and do not apply retroactively to any R8 record.
