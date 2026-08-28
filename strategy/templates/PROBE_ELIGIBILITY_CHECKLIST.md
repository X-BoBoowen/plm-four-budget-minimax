# S3-P2 Probe Eligibility Checklist

**Rule:** every field must be frozen before observation.  Any failed early hard
gate closes the record.  Completing this checklist does not authorize a probe.

## Authority and identity

- [ ] Object ID:
- [ ] PI authorization reference and scope:
- [ ] Authorization date:
- [ ] Native ML problem and source support:
- [ ] Exact inputs, outputs, domains, codomains and dimensions:
- [ ] Native learner/model access:
- [ ] Explicitly unavailable information:
- [ ] Exact uncertainty to be probed:
- [ ] Frozen assumptions and quantifiers:
- [ ] Dependency graph from local uncertainty to possible later target:

## Early immutable hard gates

- [ ] Historical-exclusion screen: no killed, parked or renamed object is
      reopened and all adjacent historical IDs are listed.
- [ ] Exact-object and dimension screen passes.
- [ ] Quantifier-consistency screen passes.
- [ ] Native target/access screen passes; no hidden oracle is used.
- [ ] Controlling quantity is neither circular nor response-defined.
- [ ] Closest-theorem field map records input/access/assumption/quantifier/
      conclusion differences.
- [ ] Direct same-object collision screen passes.
- [ ] Standardness screen rules out a routine identity, reduction, LP, sort,
      expansion or other mechanically determined result.
- [ ] Not every local outcome is occupied or intrinsically below floor.
- [ ] A source-native falsifier exists.
- [ ] Theorem-drift screen passes.

## Probe design

- [ ] Chosen probe type: `FULL-THEOREM REPRESENTATIVE KERNEL` /
      `CENTRAL-LEMMA PROBE` / `ACCESS/COUNTEREXAMPLE FALSIFIER`.
- [ ] Why each other probe type is inappropriate:
- [ ] Frozen object and permitted claim:
- [ ] Exactly one primary route:
- [ ] Exactly one adversarial falsifier:
- [ ] Exactly one certificate audit:
- [ ] Exact cap in obligations and artifacts:
- [ ] Positive signal certificate:
- [ ] Failure certificate:
- [ ] Inconclusive certificate/status:
- [ ] Signal claim limits and forbidden extrapolations:
- [ ] Search/solver/proof failure explicitly excluded as evidence.
- [ ] No replacement, family expansion, claim switch or automatic extension.
- [ ] Material post-observation amendment triggers immediate shutdown.
- [ ] Required signal label recorded verbatim where applicable.

## Authorization outcome

- [ ] `ELIGIBLE — AWAITING SEPARATE PI PROBE AUTHORIZATION`.
- [ ] `CLOSE AT EARLY HARD GATE` with gate and evidence:
- [ ] This checklist creates no mapping, intake, probe, proof, experiment or
      paper authority.
