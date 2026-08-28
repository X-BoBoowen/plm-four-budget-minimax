# Lineage and Tombstone Specification

## Three immutable levels

| Level | Required identity | Required links | Status authority |
|---|---|---|---|
| Descriptor | `<FUTURE_PHASE>-<PARENT>-D01..D03` | parent ID/hash, generation-charter hash, batch-manifest hash | descriptor file plus screen/selection registers |
| Selected child | `<FUTURE_PHASE>-<PARENT>-U01` | selected descriptor ID/hash, parent ID/hash, selection-record hash | one child file and child-freeze manifest |
| Eligibility | `<FUTURE_PHASE>-<PARENT>-E01` | child ID/hash, selected descriptor hash, parent hash | one S3-P2 eligibility audit |

Each artifact records creation time, freeze time, path, SHA-256, predecessor IDs/hashes, authoring authority, and observation state. IDs are never recycled.

## Required manifests

1. **Parent freeze manifest:** parent bytes and exactness disposition.
2. **Generation charter:** K, reserved IDs, common instructions, caps, stop rules.
3. **Batch manifest:** actual descriptor hashes, unused/failed-generation IDs, batch hash, seal time.
4. **Fatal-screen register:** first fatal gate or pass for each actual descriptor.
5. **Selection register:** fixed lexicographic comparison, unique selection or zero outcome, all tombstone strings.
6. **Child freeze manifest:** exactly one child or explicit no-child state.
7. **Eligibility record:** exactly one audit or explicit no-eligibility state.

## Nonselected preservation

Every nonselected descriptor remains byte-preserved. Its external tombstone is:

> `NOT SELECTED — ZERO CREDIT — NO SAME-PARENT REUSE IN THIS PHASE`

The tombstone means neither theorem falsity nor permanent scientific death. It means the descriptor cannot be selected, elaborated, cited as positive evidence, renamed, merged, or used to replace the chosen child in the same phase.

## Synonym and variant prevention

A lineage index must normalize, at minimum, parent ID, native interface, target, quantifier scope, dependency position, mechanism, decision effect, and route/falsifier concepts. A proposed record is the same lineage if these fields are materially equivalent despite wording, constants, dimension values, probe-type labels, or swapped positive/negative phrasing. Same-lineage variants cannot receive new IDs in the same phase.

## Historical-exclusion entry

Before any future intake executes, a separately PI-authorized historical-exclusion snapshot must include:

- all scientific kills, parks, collisions, standard-mathematics findings, no-credit records, nonselected descriptor tombstones, and process-only labels;
- normalized identity axes and exact original IDs/hashes;
- allowed future status: `EXCLUDED`, `PROCESS EVIDENCE ONLY`, or `REQUIRES NEW PI AUTHORITY`;
- explicit preservation of all Phase 1R8 dispositions, including O06/U06/E06.

This design does not create that future snapshot and does not edit the existing R8 manifest.

## Material change versus clerical repair

**Clerical repair:** spelling, broken link, formatting, or hash transcription correction that changes no scientific or selection meaning. It is append-only and records before/after hashes and time.

**Material change:** any alteration to object/interface/target/assumption/dimension/quantifier/claim, descriptor mechanism/dependency/decision effect, route/falsifier concept or cap, certificate consequence, selection criterion, or forbidden extrapolation. Material change terminates the current lineage. It cannot be repaired in phase.

## Selected-child failure

If the sole selected descriptor cannot be elaborated without material change, fails exactness/eligibility, or reaches `NO LEGAL PROBE TYPE`, then:

1. record the failure under the child/eligibility ID;
2. close or park the parent without credit;
3. leave all nonselected tombstones unchanged;
4. do not select the runner-up;
5. do not reopen generation or transfer capacity.

This establishes no-replacement by state-transition design: after selection, the only outgoing scientific-process edge is selected child -> eligibility -> close/park or later separately authorized probe consideration. There is no edge from failure back to selection or to a nonselected descriptor.

## Future reuse

Reuse in a genuinely new phase requires explicit PI authority, a new phase identity, a new historical-exclusion snapshot, and a demonstration of material scientific difference on the normalized axes. A nonselected descriptor supplies zero inherited truth, novelty, allocation, or priority credit. Its old evidence may be cited only as process provenance.

## Meaning of zero

Zero descriptors, zero screen survivors, no unique selection, failed child elaboration, or no legal eligibility are all valid terminal process outcomes. None creates a replacement right or supports a claim that the parent problem has no valuable uncertainty globally.
