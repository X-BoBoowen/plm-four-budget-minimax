# Probe-Eligibility Audit Specification

**Use:** future Pass 4 only.  This design neither constructs nor authorizes a
probe.

## 1. Required inputs

- separate PI authorization for Phase 1R8 execution;
- frozen historical-exclusion manifest hash;
- frozen Pass-1 source-ledger hash;
- one frozen Object Card ID/hash;
- one frozen Uncertainty Card ID/hash;
- unchanged `strategy/S3_P2_AMENDMENT.md` and
  `strategy/templates/PROBE_ELIGIBILITY_CHECKLIST.md` hashes.

Any mismatch yields `PARK OBJECT WITHOUT CREDIT` pending integrity review; it
cannot be repaired by scientific reinterpretation.

## 2. Audit sequence

1. Verify authority, IDs, hashes and parent inheritance.
2. Re-check all twelve S3-P2 early immutable hard gates in their original
   order; stop at the first failure.
3. Verify exact inputs, outputs, domains, codomains, dimensions, access,
   unavailable information, assumptions and quantifiers.
4. Verify dependency position and pre-signal centrality.
5. Determine whether exactly one legal S3-P2 probe type fits.
6. Record why every other type is inappropriate.
7. Judge only whether one primary route, one adversarial falsifier, one
   certificate audit and a deterministic cap can later be specified.
8. Record permitted local claim and forbidden extrapolations.
9. Record soft flags without converting them into hard-pass credit or
   ungrounded closure.
10. Compare proposed allocation with the null option and apply the portfolio
    ceiling.

## 3. Type-selection rules

### `FULL-THEOREM REPRESENTATIVE KERNEL`

Eligible only when a bounded object demonstrably carries every theorem-
critical mechanism and both frozen outcomes redirect the full target.  Unknown
representativeness cannot be waved through.

### `CENTRAL-LEMMA PROBE`

Eligible only when one exact implication/counterimplication lies on every
plausible route to the local frozen target and can be addressed by one capped
route plus one same-mechanism falsifier.  A full two-sided theorem kernel is not
required.

### `ACCESS/COUNTEREXAMPLE FALSIFIER`

Eligible only for a source-native two-world transcript, side-information
boundary or exact counterexample that tests whether the native interface
identifies the inherited target.  Generic label flips and arbitrary
off-support no-free-lunch examples are ineligible.

### `NO LEGAL PROBE TYPE`

Required when no type fits without changing the parent, uncertainty, access,
claim or assumptions.  Type shopping is prohibited.

## 4. What Pass 4 may and may not record

It may record type, eligibility reasoning, permitted local claim, observable
inputs, certificate shape, route/falsifier existence, cap concept, soft flags
and null comparison.  It may not enumerate instances, choose proof lemmas,
write a formal protocol, construct a counterexample, run a solver/search,
observe results or claim a signal.

## 5. Legal outcomes

- `PROBE-ELIGIBILITY CANDIDATE — PI REVIEW REQUIRED`
- `CLOSE BEFORE PROBE`
- `PARK OBJECT WITHOUT CREDIT`

The first outcome means only that a later PI may decide whether to authorize
formal probe design.  It is not the S3-P2 execution label
`ELIGIBLE — AWAITING SEPARATE PI PROBE AUTHORIZATION`, because no probe protocol
has yet been frozen.

## 6. Candidate acceptance test

A candidate must have immutable parents, all early hard gates passed, one
unambiguous probe type, the same native mechanism in route and falsifier, a
bounded cap concept, explicit forbidden claims, no required hidden oracle, no
replacement path and greater decision value than doing nothing at this intake
stage.  Failure of any hard condition closes; inconclusive evidence parks with
zero credit.
