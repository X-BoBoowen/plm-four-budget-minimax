# Phase 1R9 Native Object Card Schema

**Status:** `FROZEN — BEFORE PASS 1 SEARCH`  
**Freeze time:** `2026-08-10T12:44:09.2437932+08:00`  
**Execution protocol SHA-256:** `0B0669C956F5437DA8D41B30F44D395510C1748D4A468CCA683649791E2D84E7`  
**Observation state:** no query result, external paper, Round-9 source lead, Object Card content, or downstream scientific artifact had been observed.

This schema instantiates the Phase 1R8 24-field Native Object core under every exactness requirement in `strategy/p1_design/OBJECT_EXACTNESS_SPEC.md`. Each Object Card contains exactly the 24 numbered fields below, in this order, with no appendix or extra scientific field.

## Forbidden Object content

An Object Card may not contain a theorem proposal or name, uncertainty or descriptor, proof route or proof sketch, witness/counterexample construction, solver/enumeration plan, contribution claim, paper title/story, novelty/priority claim, expected result, ICLR prediction, paper-floor judgment, or probe design. A source-native falsifier is recorded only as an existence/type/interface check, never constructed.

## Exact 24-field card

1. **Object ID and allocated Source ID.** Use the immutable `R9-Oxx` assigned in frozen `OBJECT_LEAD_ALLOCATION.md`; cite exactly one allocated `R9-Sxx`, the allocation-manifest hash, creation time, and no-replacement status.
2. **Source-supported native ML problem.** State the task, actors, environment/model/data-generating elements, and why this is a source-native problem rather than a manufactured mathematical proxy.
3. **Verified phenomenon or native decision.** State only what the admitted primary source and pinpoint locus verifies: an observed phenomenon, operational decision, or both. Separate source fact from analyst inference.
4. **Source and exact locus.** Give frozen Source ID, full bibliographic/version identity, primary/full-text status, and exact page plus section/theorem/proposition/definition/figure/experiment locus. No abstract-only support.
5. **Why the ML community should care.** Explain relevance of the native problem and decision only. No paper story, contribution claim, novelty inference, or predicted result.
6. **Native learner/system.** Give the exact agent, model, controller, auditor, or procedure whose decision is evaluated.
7. **Observed transcript and input domain.** List every observed datum, representation, timestamp, sample/query channel, random seed visibility, and conditioning variable; define the input type/domain and encoding.
8. **Outputs/actions and codomain.** Define the exact decision/output space, map signatures, evaluation object, and any metric needed to compare outputs.
9. **Feedback and interaction order.** Give the chronological order of environment/data choices, learner observations/actions, labels/rewards/losses/gradients, updates, evaluation, and adversarial choices; prevent anticipatory access.
10. **Explicitly unavailable information.** Enumerate absent labels, natural membership, optima, comparators, hidden state, counterfactuals, future data, oracles, simulators, planners, occupancies, sweeps, unexecuted actions/experts, and any other inaccessible primitive relevant to the record.
11. **Target risk/utility and target availability.** Define whether the target is prediction, decision, estimation, control, identification, auditing, or impossibility; give its codomain/metric and explain how evaluation is defined under the same native access without making the target a learner input.
12. **Randomness and probability spaces.** Identify data, learner, environment, source, and adversary randomness; state relevant sample/measurable spaces, conditioning information, probability domain, and expectation/high-probability semantics.
13. **Exact quantifier order.** Write the universal, existential, probabilistic, accuracy, confidence, algorithm, instance, scale, and time quantifiers in order. Distinguish source facts from any Object-level admissible class; do not formulate a theorem.
14. **Types, domains, codomains, and dimensions.** Type every map/vector/tensor/state/action. Mark every cardinality/shape/horizon exactly as either a fixed constant with value or a symbolic scalable variable with declared range and dependency. `finite`, `large`, or `bounded` without a declared role is not exact.
15. **Asymptotic and finite axes.** State which declared variables may scale or tend to a limit, which remain fixed, the order/uniformity of limits, and whether each source fact is finite-sample, finite-time, population, or asymptotic. If no asymptotic statement is used, say so.
16. **Compute/oracle model.** Define the actual encoded input, allowed operations and queries, charged variables, runtime/memory/resource measure, and information-theoretic versus computational status. List every callable oracle; undeclared planning, occupancy, simulator, sweep, or all-action access is forbidden.
17. **Source-supported assumptions and realism.** List structural/statistical/environment assumptions, which source locus supports each, and their native realism. An assumption cannot repair missing access. Identify any local restriction and state that it is not exhaustive without a frozen reduction.
18. **Historical eight-axis comparison.** Compare ML problem, learner input, unavailable information, target, mathematical object, exact uncertainty placeholder `NOT YET EXTRACTED`, source-native falsifier class, and closest theorem community against the nearest `R9-HX-*` families. Record hard/process/inactive/warning semantics without field-wide exclusion or novelty credit.
19. **Closest-theorem direct field map.** Use at most one closest primary theorem and compare only input/access, target, assumptions, quantifiers, and conclusion. Give exact theorem/proposition/page/section locus. State exact residual difference or insufficient evidence; a search non-hit is zero credit.
20. **Direct-collision and standardness result.** Record same-object collision, exact residual difference, routine standard-mathematics determination, or `INSUFFICIENT EVIDENCE`. Compare only frozen evidence; do not perform full S1 lineage, G7/G8/G9, paper-floor, or contribution-stack review.
21. **Potential source-native falsifier existence and type.** Use `YES`, `NO`, or `UNRESOLVED`; if yes, name only a source-native adversarial test class under the inherited interface and the source relation. Do not give a witness, values, construction, route, or probe.
22. **Earliest S3-P2 fatal gate and exactness status.** Audit the twelve immutable early gates in order and record the first certified failure, or `NONE FOUND IN PASS 2`. Also state whether any type/domain/codomain/dimension/access/quantifier/target/interaction/compute contradiction remains. Absence of a failure is not truth or novelty evidence.
23. **Field-level evidence confidence.** For fields 2–22, assign `HIGH`, `MEDIUM`, or `LOW`, cite the reason and missing primary evidence, and distinguish source fact from analyst inference. Confidence cannot compensate for a fatal gate.
24. **Object disposition.** Use exactly one legal label from the section below. The disposition confers zero truth, novelty, theorem, paper-floor, or allocation credit.

## Legal field-24 labels

Positive parent labels:

- `OBJECT EXACT — DESCRIPTOR GENERATION MAY BE CONSIDERED`;
- `OBJECT EXACT — GLOBAL REDUCTION UNRESOLVED`.

Exact fatal or no-credit closures:

- `CLOSE — PROBLEM IDENTITY`;
- `CLOSE — HISTORICAL REOPENING`;
- `EXACT-OBJECT FAILURE — CLOSE BEFORE DESCRIPTOR SLATE`;
- `CLOSE — HIDDEN ORACLE/NONOBSERVABLE`;
- `CLOSE — DIRECT COLLISION`;
- `CLOSE — STANDARD MATHEMATICS`;
- `CLOSE — NO SOURCE-NATIVE FALSIFIER`;
- `CLOSE — EVERY LOCAL OUTCOME SUB-FLOOR`;
- `EVIDENCE INSUFFICIENT — NO CREDIT`.

An exact-object failure must append the first failed category, for example `UNSPECIFIED DIMENSION`, `TYPE/DOMAIN MISMATCH`, `QUANTIFIER CONTRADICTION`, or `INTERACTION-ORDER CONFLICT`, without changing the base closure semantics.

## Separate P1 exactness audit

Each Object directory contains `OBJECT_EXACTNESS_AUDIT.md`, separate from the 24-field card. It may contain only:

1. Object ID, Source ID, card path/hash, authority, and observation state;
2. map/type/domain/codomain compatibility table;
3. fixed-versus-symbolic-scalable dimension register;
4. unspecified-dimension check;
5. observed-versus-unavailable access check;
6. target-availability and metric check;
7. interaction-order and randomness check;
8. literal quantifier-order check;
9. asymptotic-axis and uniformity check;
10. compute/oracle/input-encoding check;
11. local-restriction/hidden-reduction check;
12. historical and source inheritance check;
13. first exactness or early fatal failure, if any; and
14. the same field-24 disposition.

The audit cannot add scientific content, repair the card, create an uncertainty, choose a probe type, or propose a route.

## Validation, freeze, and no replacement

A card is complete only when it has exactly 24 fields, all allocated-source and pinpoint-locus references resolve, all required types/dimensions/quantifiers/access facts are explicit, the separate exactness audit agrees, and the disposition is legal. `OBJECT EXACT` means only that no Pass-2 exactness/early-fatal closure has been certified.

The card and audit bytes are then hashed in `OBJECT_FREEZE_MANIFEST.md`. Any material edit after freeze closes the lineage. Object closure, low evidence, source weakness, or downstream failure cannot allocate a third lead, replace the Object, reuse its ID, or change the frozen source-to-Object selection.
