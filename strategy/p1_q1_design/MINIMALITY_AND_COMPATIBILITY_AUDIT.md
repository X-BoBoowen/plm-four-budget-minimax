# Q1 Minimality and Compatibility Audit

## 1. Audit basis

The five core artifacts were frozen before tests under manifest SHA-256
`5ED67634B25073CE85E664A63D04BBAB359A23AD3310441BA12FEC8449E41C84`.
No core byte has been changed after the observed regression/stress failures.

## 2. Formal footprint

The nonauthoritative diff names exactly four existing P1 targets:

1. `strategy/P1_INTAKE_GOVERNANCE.md`;
2. `strategy/p1_design/SLATE_GENERATION_SPEC.md`;
3. `strategy/p1_design/UNCERTAINTY_DESCRIPTOR_SCHEMA.md`;
4. `strategy/p1_design/SELECTION_PROTOCOL.md`.

It proposes no S3-P2, Object-schema, K=3, simultaneous-generation,
no-replacement/refill, Layer-1, Layer-2, zero-credit, or parent/domain-
exhaustion change. It keeps exactly 24 fields and adds only fixed internal
substructures. As a textual patch footprint, it is minimal.

## 3. State-machine compatibility

The state graph meets the PI's required order:

- contract/charter before generation;
- all raw bytes and complete raw manifest before any GV output;
- no partial-result exposure to the batch generator;
- terminal no-repair/no-rerun/no-fill ID closure;
- separate GV register;
- unchanged Layer 1 on GV-pass only and unchanged Layer 2.

GV failure still consumes K. The design makes no slot-saving or survivor-yield
claim. Validator crash/nondeterminism/authority mismatch blocks rather than
passes. This part is S3-P2/P1 compatible.

## 4. Twenty-four-field adequacy

For a **new prospectively formatted descriptor**, the six field-internal tables
are sufficient to run the eleven syntactic/declarative predicates. They do not
add scientific fields or a second descriptor.

They are not sufficient to establish the two semantic properties demanded by
the fatal criteria:

1. whether a descriptor-local total map, metric or equivalence relation
   actually changes the admissible instance class or functions as a new
   assumption; and
2. whether an inherited access/type declaration faithfully means what the
   parent prose means.

The contract can check declarations and graphs, not their semantic honesty.
Calling those checks mechanical would be false.

## 5. Object-schema question

No machine-readable parent primitive registry exists. Consequently, the
frozen core correctly downgrades semantic inheritance, access and assumption
compatibility to Layer 1. The only ways to strengthen GV are:

- modify the Object schema to create authoritative typed/access/assumption
  primitives;
- build an expert semantic interpreter over parent prose; or
- accept self-declared provenance as sufficient.

The first triggers kill criterion 11 and ceases to be minimal Q1. The second
violates stable finite/reproducible predicate rules and approaches Q2. The
third fails the hidden-restriction/access stress controls and kill criterion 7.
No legal fourth option is present in the frozen design.

## 6. R9 compatibility

The proposed substructures did not exist in R9's immutable 24-field bytes.
Strict contract replay therefore rejects all nine at P02, including the two
mandatory Layer-1 standardness controls. A legacy prose adapter would be a new
unfrozen predicate layer and would use semantic interpretation. It cannot be
added after contract freeze and cannot support certification.

The R9 same-byte result remains zero; no descriptor is repaired or promoted.

## 7. Box-filling and governance complexity

The proposed tables add substantial fixed formal surface inside six of 24
fields. They can improve declaration discipline, but they also reward formal
completion without scientific value: all six well-formed but standard/
collided/weak/false/unnatural/semantically-circular controls pass GV, as they
should. Layer 1 remains necessary.

This is acceptable only if the formal layer clears the required mechanical
separation. Because it does not, the added surface becomes governance cost
without a certified boundary benefit. Extending the language until semantic
honesty is decidable would approach a formalization stage comparable to Q2.

## 8. Fatal-criterion audit

| Criterion group | Result |
|---|---|
| Mutable draft, feedback, repair, rerun, replacement/refill | pass; forbidden by state graph |
| Scientific predicates or repair suggestions | pass; absent |
| Frozen-byte reproducibility for declared syntax | pass prospectively |
| R9 standardness controls must GV-pass | **fail: both receive P02 nonpass** |
| Local definitions cannot smuggle assumption/access/restriction | **fail: AC-S01 and AC-S02 pass formal GV** |
| No Object-schema change required for full promised boundary | **fail: a parent registry is required to close inheritance semantically** |
| Complexity remains below Q2 | fail if repaired; current limited version is simple but insufficient |
| No post-freeze amendment needed | core stayed frozen; passing tests would require forbidden amendment |

## 9. Compatibility verdict

`MINIMAL TEXTUAL FOOTPRINT, BUT MECHANICAL-SEPARATION BAR NOT MET`.

The one-shot seal architecture is coherent, but the primitive-provenance
contract cannot satisfy the full acceptance bar without either semantic
judgment or an Object-schema/formalization expansion. Under the frozen kill
rules, Q1 cannot be recommended for adoption and Q3/null remains controlling.
