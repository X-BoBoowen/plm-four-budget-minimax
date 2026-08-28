# Research-Uncertainty Card Schema

**Use:** future Pass 3 only, after a parent Object Card is frozen.  This is a
blank schema and creates no uncertainty.

## One-parent/one-uncertainty rule

Each admitted parent may receive exactly one card.  The parent cannot be
edited, exchanged or reinterpreted.  A failed uncertainty is not replaced in
the same phase.

## Required fields

1. **Uncertainty ID.** Stable child ID.
2. **Parent ID and SHA-256.** Must match the frozen Object Card exactly.
3. **One-sentence exact uncertainty.** One proposition or
   counterproposition, independently true or false.
4. **Inherited inputs and target.** Verbatim parent fields with no new access.
5. **Exact quantifiers.** Order over instances, data, randomness, algorithms,
   adversaries and parameters.
6. **Assumptions.** Inherited assumptions plus any explicitly proposed local
   restriction; a restriction that changes the native problem closes the card.
7. **Independent truth/falsity test.** Why both truth values are coherent and
   do not depend on the desired paper conclusion.
8. **Why this is not the full paper.** Exact later obligations excluded.
9. **Dependency position.** Where the proposition lies between native problem
   and any possible later target, without drafting that target.
10. **Future decision if true.** The bounded allocation choice a certified
    true signal would inform; no automatic advance.
11. **Mechanism that dies if false.** Specific mechanism closed by a certified
    falsifier.
12. **Closest primary theorem.** Exact source and locus.
13. **Residual difference.** Input/access/assumption/quantifier/conclusion
    difference; no novelty claim.
14. **Standardness risk.** Could identity, sorting, LP, Taylor expansion,
    routine concentration or an existing reduction mechanically settle it?
15. **Native falsifier class.** Same mechanism and same interface; no generic
    arbitrary-label or off-support no-free-lunch construction.
16. **Possible probe type.** One S3-P2 type or `NO LEGAL PROBE TYPE`.
17. **Why other types are inappropriate.** Prevent type shopping.
18. **Expected proof obligation.** One local obligation, not a proof plan.
19. **Cap concept.** Finite obligations/artifacts sufficient for an eligibility
    decision, without writing the probe protocol.
20. **Forbidden extrapolations.** Novelty, theorem lift, efficiency, paper
    floor, Idea eligibility and any type-specific unsupported claim.
21. **Pre-signal soft flags.** G7/double-breakthrough, G8/branch value,
    G9/contribution stack, quantifier lift, efficiency and ICLR-floor
    uncertainties; flags give no pass credit and are not sole kill rules.
22. **Uncertainty disposition.** Exactly one legal value below.

## Legal dispositions

- `UNCERTAINTY-VALID`
- `CLOSE — RESTATES FULL OPEN PROBLEM`
- `CLOSE — NOT CENTRAL`
- `CLOSE — CIRCULAR`
- `CLOSE — STANDARD/ROUTINE`
- `CLOSE — NO CAPPED ROUTE`
- `CLOSE — NO INDEPENDENT FALSIFIER`
- `CLOSE — THEOREM DRIFT`
- `CLOSE — ALL OUTCOMES INTRINSICALLY SUB-FLOOR`

## Centrality acceptance test

Before eligibility, the card must name the same frozen mechanism affected by
both truth and falsity, explain a concrete allocation change in both cases,
and show that no plausible route to the stated local decision bypasses the
uncertainty.  “Important,” “interesting” or “needed for our story” is not a
centrality proof.

## Freeze semantics

`UNCERTAINTY-VALID` means only structurally eligible for Pass 4.  The card is
hashed.  A material amendment closes it; it cannot be replaced by another
uncertainty from the same parent during the phase.
