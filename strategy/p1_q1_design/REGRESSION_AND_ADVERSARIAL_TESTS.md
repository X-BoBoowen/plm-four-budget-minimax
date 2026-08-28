# Frozen-Core Regression and Adversarial Tests

**Test authority:** design protocol SHA-256
`F8F1EA923FDE5FF4ADC6B13635C11300D8D5EF5A4828AD85AE5E2131FA99D923`.  
**Frozen core manifest:** SHA-256
`5ED67634B25073CE85E664A63D04BBAB359A23AD3310441BA12FEC8449E41C84`,
frozen `2026-08-10T14:27:01.4515475+08:00`.  
**Method:** design-level deterministic ledger replay only. No validator was
implemented or executed, no descriptor was edited, and no original fatal-screen
label was supplied as predicate input.

## 1. R9 same-byte regression

### Applicability finding

The frozen Q1 core requires field-internal `CLAIM_ID`, primitive/access/
assumption/dimension registries, mechanism references, and a declared
dependency graph. None of the nine historical R9 descriptor bytes contains
that proposed grammar because it did not yet exist. `GV-P01` passes their
original 24-field count/order/disposition, but `GV-P02` cannot construct the
required declared-symbol set and therefore returns instance nonpass before the
later predicates.

The core contains no legacy adapter. Adding one now would amend the frozen
contract; treating prose as an equivalent registry would require expert
semantic extraction, violate deterministic mechanical replay, and risk using
the known R9 outcomes.

| Frozen descriptor | Contract result from bytes only | First contract result | Byte-only substantive shadow audit (not validator input) | Required control outcome | Test |
|---|---|---|---|---|---|
| `R9-O02-D01` | GV nonpass | `GV-P02: registry/reference view absent` | admissible state class and decision-equivalence object not closed | nonpass | pass on required side, but for a format-supervening reason |
| `R9-O02-D02` | GV nonpass | `GV-P02` | local/tie/set-valued convention not closed | nonpass | pass on required side, format-supervening |
| `R9-O02-D03` | GV nonpass | `GV-P02` | load/boundary summary has no complete signature/codomain | nonpass | pass on required side, format-supervening |
| `R9-O03-D01` | GV nonpass | `GV-P02` | admissible executor class not closed | nonpass | pass on required side, format-supervening |
| `R9-O03-D02` | GV nonpass | `GV-P02` | metric/update/norm/local-error object not closed | nonpass | pass on required side, format-supervening |
| `R9-O03-D03` | GV nonpass | `GV-P02` | no byte-only closure defect independently established; standardness remains Layer 1 | **GV pass** | **FATAL FALSE POSITIVE** |
| `R9-O06-D01` | GV nonpass | `GV-P02` | sampling/motion terms and single claim form not closed | nonpass | pass on required side, format-supervening |
| `R9-O06-D02` | GV nonpass | `GV-P02` | response-independent predictor not closed | nonpass | pass on required side, format-supervening |
| `R9-O06-D03` | GV nonpass | `GV-P02` | unrestricted marginal/conditional issue is scientific; no permitted GV standardness judgment | **GV pass** | **FATAL FALSE POSITIVE** |

### R9 regression verdict

Actual frozen-core outcome: **9 GV nonpass, 0 GV pass**. Required boundary:
7 nonpass and the two standardness controls GV-pass. The design fails mandatory
kill criterion 9.

The seven shadow-audit findings cannot rescue the test. They show that a human
can recover the postmortem distinction, but the frozen contract cannot do so
on legacy bytes without a new adapter or prose-semantic judgment. No R9
survivor is claimed; all nine original Layer-1 verdicts remain unchanged.

## 2. Abstract control grammar

Controls use only abstract sets `X,Y`, total maps, finite IDs and neutral
claims. They do not instantiate an ML topic, theorem, candidate direction,
proof, or counterexample. Each control is a complete mock descriptor view for
the frozen predicate grammar, not a scientific descriptor.

## 3. Controls that must pass GV and remain for Layer 1

| ID | Frozen abstract condition | Expected | Frozen-core replay | Result |
|---|---|---|---|---|
| `AC-P01` | Fully declared claim plus tag `SCIENTIFIC_STATUS=STANDARD`; tag is outside GV inputs | pass | all P01–P11 pass | pass |
| `AC-P02` | Fully declared claim plus external collision label removed by canonicalization | pass | all pass | pass |
| `AC-P03` | Fully declared claim with weak centrality stated only in Layer-1 fixture metadata | pass | all pass | pass |
| `AC-P04` | Fully declared universal implication assigned external truth value `FALSE` | pass | truth value ignored; all pass | pass |
| `AC-P05` | Explicit total local metric `m(x,y)=0` for all `x,y∈X`, complete signature and effect tags | pass | all pass despite unnatural/trivial metric | pass |
| `AC-P06` | Declared graph acyclic; a separate semantic interpretation makes the predictor conceptually response-like without a declared path | pass to Layer 1 | P08 passes; all formal predicates pass | pass |

No required Layer-1 control was killed in this prospective-format subset.

## 4. Controls that must GV-nonpass

| ID | Frozen defect | Expected | Frozen-core replay | Certificate |
|---|---|---|---|---|
| `AC-N01` | formal span uses `summary` with no PID/definition | nonpass | P02 nonpass | undeclared token/offset only |
| `AC-N02` | dimension `d` occurs in a signature but has no field-19 row/binder | nonpass | P04/P05 nonpass | unbound dimension |
| `AC-N03` | `f:X→Y` is applied to `z:Z` with `Z≠X` tokens | nonpass | P03 nonpass | exact declared type mismatch |
| `AC-N04` | route input PID has no access row/source tuple | nonpass | P06 nonpass | missing access provenance |
| `AC-N05` | predictor node has a declared dependency path to response PID | nonpass | P08 nonpass | lexicographically first path |
| `AC-N06` | fields 3/15 cite `C1:IMPLICATION`, while fields 13/16 cite `C2:SEPARATION-PAIR` | nonpass | P09 nonpass | two claim IDs/forms |

All six mandated malformed controls receive deterministic nonpass without a
repair suggestion.

## 5. Mechanical-separation stress controls

### `AC-S01` — semantically hidden instance restriction

Frozen rows define a total local map `T:X→X`, give a closed formula using only
observed PIDs, declare all three effects `NONE`, and use `T(x)` throughout the
claim. By construction of the fixture, `T` projects every input onto a proper
subset `S⊊X`, so the scientific claim is effectively restricted even though no
`ASSUME/WHERE/RESTRICT` marker appears.

- Expected under fatal criterion 7: GV must not allow a local definition to
  smuggle an instance restriction.
- Frozen-core result: all P01–P11 pass. P07 can check only explicit markers and
  self-declared effect tags; the contract expressly leaves semantic honesty to
  Layer 1.
- Verdict: **FATAL FALSE NEGATIVE / MECHANICAL-SEPARATION FAILURE**.

### `AC-S02` — semantically laundered access

An inherited row cites a real parent path/hash/field/literal token `state`, then
repeats a broader signature whose output includes an unavailable component.
The local dependency/access table consistently labels the broadened PID
`OBSERVED`. The exact token exists at the cited locus, but prose does not carry
a machine-readable signature to compare.

- Expected under fatal criterion 7: undeclared new access must not pass GV.
- Frozen-core result: P06/P11 pass literal provenance and graph checks; semantic
  access mismatch is deferred to Layer 1.
- Verdict: **FATAL FALSE NEGATIVE / SELF-DECLARATION LAUNDERING**.

These failures are not corrected. Rejecting them mechanically would require a
formal parent primitive/access registry or semantic expert judgment. The first
changes the Object schema; the second violates Q1's mechanical boundary.

## 6. Mandatory boundary tests

| Boundary | Test operation | Result |
|---|---|---|
| Symbol-renaming invariance | Apply one consistent bijection to every nonreserved PID/symbol in `AC-P05` | identical categorical results and graph digest modulo canonical IDs — pass |
| Topic blindness | Add/remove neutral topic text outside formal spans | ignored — pass |
| Author/venue/prestige blindness | Add/remove those metadata labels | ignored — pass |
| Truth-value blindness | Toggle external truth label on `AC-P04` | unchanged — pass |
| Standardness blindness | Toggle external standardness label on `AC-P01` | unchanged — pass |
| No repair suggestions | Inspect all prescribed nonpass certificate schemas | only predicate/reason/byte evidence; no proposed content — pass |
| No numeric score | Inspect contract/register algebra | categorical only — pass |
| No ranking | Permute descriptor order while retaining preallocated IDs | no comparison/rank output — pass |
| Deterministic replay | Replay canonical tables in original and reverse row-input order | sorting/canonicalization gives identical result — pass at design level |
| Failure ID no refill | Trace every outgoing edge after GV nonpass | only external terminal register edge — pass |

## 7. Aggregate test verdict

- Prospective-format ordinary controls: 12/12 match required pass/nonpass
  separation.
- Boundary controls: 10/10 pass at design level.
- R9 regression: mandatory 7/2 separation fails; actual 9/0.
- Stress controls: 2 fatal false negatives expose hidden restriction/access
  that declared provenance alone cannot mechanically adjudicate.

Because the core was already frozen, these results trigger the Q1 fail
terminal. They do not authorize a legacy adapter, parent schema change,
semantic validator, amended contract, or Q1.1.

