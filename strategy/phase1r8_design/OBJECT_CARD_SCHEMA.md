# Native Object Card Schema

**Use:** future Pass 2 only.  This is a blank schema, not an instantiated
Object Card.

## Forbidden content

An Object Card may not contain a paper story, contribution claim, aspirational
theorem, central bridge, proof route, probe design, positive/negative result,
ranking, novelty claim or anticipated acceptance argument.  “Potential
falsifier” is an existence-and-native-type check only.

## Required fields

1. **Object ID.** Stable Round-8 ID; no recycled historical ID.
2. **Source-supported ML problem.** Plain-language native problem, not a
   mathematical proxy.
3. **Verified phenomenon/decision.** What the cited evidence actually shows
   or what decision the learner must make.
4. **Source and exact locus.** Frozen Pass-1 source IDs plus page/theorem/
   figure/section.
5. **Why ICLR should care.** Community relevance of the native problem only;
   no paper story or predicted result.
6. **Native learner/system.** The actual agent, model or procedure.
7. **Inputs.** Complete observed data and representation.
8. **Outputs/actions.** Exact learner decision space.
9. **Feedback.** Timing, labels/rewards/gradients and interaction protocol.
10. **Unavailable information.** Explicit absent labels, optima, oracles,
    simulators, comparators, planners, occupancies, sweeps and future data.
11. **Target risk/utility.** Exact evaluation target available under native
    access.
12. **Randomness.** Data, learner, environment and adversary randomness.
13. **Interaction order.** Quantified order of moves and observations.
14. **Dimensions/types.** Domains, codomains, shapes, horizons and finite/
    continuous status.
15. **Asymptotic axes.** Variables permitted to scale and those fixed.
16. **Compute/oracle model.** Declared operations, runtime representation and
    all callable oracles.
17. **Assumptions.** Source-supported structural/statistical assumptions and
    their realism; none may repair hidden access.
18. **Historical eight-axis map.** ML problem, learner input, unavailable
    information, target, mathematical object, uncertainty placeholder limited
    to “not yet extracted,” falsifier class and closest theorem community.
19. **Closest-theorem field map.** Input/access/assumption/quantifier/
    conclusion comparison; search non-hit is zero credit.
20. **Direct-collision result.** Same-object collision, residual difference or
    insufficient evidence.
21. **Potential source-native falsifier exists?** `YES` with type and source
    relation, `NO`, or `UNRESOLVED`; no construction.
22. **Earliest fatal gate.** First S3-P2 early hard gate failed, or `NONE FOUND
    IN PASS 2`; absence of failure is not truth/novelty evidence.
23. **Evidence confidence.** Field-by-field `HIGH/MEDIUM/LOW` with missing
    primary evidence; confidence cannot compensate for a hard failure.
24. **Object disposition.** Exactly one legal value below.

## Legal dispositions

- `OBJECT-VALID — FREEZE FOR PASS 3`
- `CLOSE — PROBLEM IDENTITY`
- `CLOSE — HISTORICAL REOPENING`
- `CLOSE — OBJECT/QUANTIFIER INVALID`
- `CLOSE — HIDDEN ORACLE/NONOBSERVABLE`
- `CLOSE — DIRECT COLLISION`
- `CLOSE — STANDARD MATHEMATICS`
- `CLOSE — NO SOURCE-NATIVE FALSIFIER`
- `CLOSE — EVERY LOCAL OUTCOME SUB-FLOOR`
- `EVIDENCE INSUFFICIENT — NO CREDIT`

## Validation and freeze

Validation checks all 24 fields, exact source loci, dimensional consistency,
interaction order, native target availability, the historical map and earliest
fatal gate.  `OBJECT-VALID` means only that no early closure has yet been
certified.  It gives no theorem, novelty, paper-floor or allocation credit.

The valid byte stream is hashed and logged.  Any material post-freeze change
closes the parent and its descendants; a downstream uncertainty may never
rewrite it.
