# Uncertainty Descriptor Schema

## Instance rule

Each future descriptor is exactly one file containing exactly the following 24 numbered fields, in this order. No extra scientific field, appendix, footnote, attachment, proof sketch, or alternate version is permitted. The immutable descriptor is frozen as `GENERATED — UNASSESSED`; fatal-screen and selection results live in separate registers so the bytes never change.

1. **Descriptor ID.** Preallocated immutable ID under the frozen parent; no semantic name.
2. **Parent Object ID and SHA-256.** Exact parent identity and frozen byte hash.
3. **One-sentence local uncertainty skeleton.** One declarative question/uncertainty only; no theorem name or paper story.
4. **Inherited native interface.** Exact reference to observed transcript, interaction order, computational input, and unavailable information; list no new access.
5. **Proposed exact quantifier scope.** Full local universal/existential/probabilistic order and declared dimension ranges.
6. **Strict-subproblem audit.** State the parent target and the proper logical restriction/dependency that makes this less than the whole task; `SAME AS FULL TASK` is fatal.
7. **Dependency position.** The exact decision edge from this uncertainty to whether one child deserves eligibility; identify prerequisites and downstream obligations without a proof plan.
8. **Truth allocation effect.** What future resource-allocation decision changes if the exact local statement receives a valid signal; no scientific credit claim.
9. **Falsity/counterexample allocation effect.** What allocation changes under a certified falsity/counterexample/route failure; distinguish it from inconclusive.
10. **Same-mechanism requirement.** Name the single structural mechanism that both the route-cap concept and falsifier-cap concept address; different mechanisms are fatal.
11. **Centrality/bypass audit.** List any source-backed or standard route that bypasses the uncertainty. If a credible bypass leaves parent allocation unchanged, mark fatal.
12. **Obvious-standardness audit.** Compare the local uncertainty to identities, sorting, LP feasibility, Taylor expansion, standard concentration, direct theorem specialization, and already mechanically determined outcomes using only frozen evidence.
13. **Source-native falsifier class.** Identify one adversarial test class available under the inherited native interface; no witness construction.
14. **Possible S3-P2 probe type.** Exactly one of `FULL-THEOREM REPRESENTATIVE KERNEL`, `CENTRAL-LEMMA PROBE`, `ACCESS/COUNTEREXAMPLE FALSIFIER`, or `NO LEGAL PROBE TYPE`.
15. **Route-cap concept.** State the prospective route category and charged resource units/artifact ceiling, not mathematical steps, witness values, or a proof plan.
16. **Falsifier-cap concept.** State the distinct adversarial category and charged units/artifact ceiling aimed at field 10's same mechanism.
17. **Legal inconclusive interpretation.** Exact condition under which cap exhaustion yields no truth/falsity evidence and closes/parks without credit.
18. **Global-resolution requirement.** Exactly `REQUIRED`, `NOT REQUIRED`, or `UNRESOLVED`, followed by a reason tied to the permitted local output—not to proof convenience.
19. **Dimension/cap consistency.** For every symbolic or fixed dimension, state whether the two cap concepts are exhaustive, positive-only, falsifier-only, or nonexhaustive; identify any hidden reduction.
20. **Inherited-assumption audit.** List parent assumptions used unchanged and confirm no new assumption is introduced.
21. **Theorem-drift risk.** State the nearest forbidden change in object, access, target, assumption, dimension, quantifier, or claim.
22. **Forbidden extrapolations.** Enumerate what a future signal, route failure, or inconclusive outcome cannot support.
23. **Evidence confidence.** `HIGH`, `MEDIUM`, or `LOW`, with a source-bounded reason about descriptor typing/standardness/centrality only; never expected truth.
24. **Descriptor disposition.** At batch freeze this must be exactly `GENERATED — UNASSESSED — ZERO CREDIT`. Later results are append-only external records referencing the descriptor hash.

## Fatal semantic tests

A descriptor is ineligible at Layer 1 if any of these holds: parent inheritance mismatch; hidden access; ill-typed or dimensionally unspecified scope; quantifier contradiction; full-task restatement; circular/response-defined uncertainty; direct obvious standard reduction; credible bypass; no source-native falsifier; theorem drift; route/falsifier mechanism mismatch; or a cap described as globally exhaustive without a reduction.

`LOW` evidence confidence is not itself fatal. It becomes relevant only at the eighth lexicographic selection criterion after every fatal gate passes.

## Prohibited descriptor content

The following are forbidden anywhere in a descriptor:

- proof plan or proof steps;
- witness construction or candidate values;
- instance enumeration, grid, solver, or symbolic-search design;
- theorem name or named result proposal;
- main-paper story or contribution stack;
- novelty/priority claim;
- ICLR prediction, paper-floor claim, or Area-Chair pitch;
- proof-easiness score or runtime optimism;
- expected positive result/probability;
- source prestige;
- result-conditioned alternative or amendment;
- ranking against descriptors under another parent.

Violating this section is `FAILED AT GENERATION — DESCRIPTOR CONTENT LEAKAGE`, preserved in lineage with zero credit. No replacement is generated.

## Descriptor versus later child

The descriptor allocates one local uncertainty before selection. A later selected-child record may only formalize what is already fixed in fields 3–22. It may not introduce a new mechanism, assumption, access primitive, target, quantifier direction, dimension restriction, route family, or falsifier. If exact elaboration requires such a material change, the selected child closes and no runner-up is promoted.
