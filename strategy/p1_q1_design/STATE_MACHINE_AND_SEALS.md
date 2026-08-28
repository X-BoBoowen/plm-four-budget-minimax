# Q1 State Machine and Seal Semantics

**Status:** `PROPOSED / NONAUTHORITATIVE / CORE-FREEZE INPUT`  
**Governing design protocol:** SHA-256
`F8F1EA923FDE5FF4ADC6B13635C11300D8D5EF5A4828AD85AE5E2131FA99D923`.

## 1. Exact legal path

```text
S0  PARENT_FROZEN
 → S1  CHARTER_AND_GV_CONTRACT_FROZEN
 → S2  K_IDS_PREALLOCATED
 → S3  ONE_SHOT_BATCH_AUTHORING
 → S4  ALL_ACTUAL_CANDIDATE_BYTES_FROZEN
 → S5  RAW_BATCH_MANIFEST_FROZEN
 → S6  GV_EXECUTED_ON_FROZEN_BYTES
 → S7  GV_VERDICT_REGISTER_FROZEN
 → S8  LAYER1_ON_GV_PASS_ONLY
 → S9  LAYER2_UNCHANGED
 → S10 TERMINAL_OR_SEPARATELY_AUTHORIZED_BOUNDARY
```

There is no reverse edge, repair edge, retry edge, replacement edge, refill
edge, transfer edge, or alternate-contract edge.

## 2. State definitions

### S0 — `PARENT_FROZEN`

Required seal: parent ID, exact path, SHA-256, disposition, freeze time, and the
existing P1 parent evidence. A parent hash mismatch is systemic `BLOCK`, not an
individual descriptor failure.

### S1 — `CHARTER_AND_GV_CONTRACT_FROZEN`

Before any candidate byte exists, the generation charter freezes:

- parent path/hash;
- K=3 hard cap and reserved IDs;
- the unchanged 24-field schema plus fixed internal GV substructures;
- the exact GV contract/version/hash and predicate-ledger hash;
- common authoring instructions, existing caps, distinctness and stops;
- the ban on validator invocation/output before S5;
- the fact that GV nonpass is terminal, consumes the reserved ID, and cannot
  create a fill right.

The author sees the contract as an ex ante authoring specification. No GV
engine, report, partial predicate result, or equivalent structured checker is
available in S1–S5.

### S2 — `K_IDS_PREALLOCATED`

Exactly the existing at-most-three administrative IDs are reserved. An unused
or generation-failed ID remains closed. Q1 creates no new ID class and changes
no K semantics.

### S3 — `ONE_SHOT_BATCH_AUTHORING`

All candidates are authored under one frozen charter without any GV or
scientific-screen output. “One-shot” means one authoritative byte emission per
actual ID before any validator result. Ordinary private drafting/deliberation
inside the existing authoring cap is not a second stage, but invoking a GV
predicate engine, receiving a structured closure report, or submitting a draft
for pass/fail feedback is forbidden.

The audit boundary is institutional: the generator may know the public
contract but may not receive a validator artifact. Process logs must show zero
GV invocations and zero GV outputs before S5. Undisclosed internal reasoning is
not certified as error-free and gives no extra right.

### S4 — `ALL_ACTUAL_CANDIDATE_BYTES_FROZEN`

Each actual candidate is closed for writing and hashed. Fewer than K actual
files remain legal. Individual hashes alone do not authorize GV because the
complete batch inventory has not yet been committed.

### S5 — `RAW_BATCH_MANIFEST_FROZEN`

The raw manifest contains, in preallocated ID order:

- `ACTUAL`, exact path and SHA-256 for every candidate file; or
- the existing generation-stop/unused status and `NO FILL RIGHT` for every
  absent ID;
- parent, charter, GV contract and predicate-ledger hashes;
- seal time and observation statement that no GV output existed.

The manifest itself is hashed. Only this seal enables S6. The canonical name
must be fixed by any adopting phase protocol before authoring; no post-screen
path note may be called the original seal.

### S6 — `GV_EXECUTED_ON_FROZEN_BYTES`

Inputs are limited to the S5 manifest, its referenced candidate bytes, the S0
parent bytes/loci, and the S1 frozen GV artifacts. Every actual ID receives all
predicates. No result is exposed until every actual ID has a complete result
record, preserving batch outcome independence.

### S7 — `GV_VERDICT_REGISTER_FROZEN`

For each actual ID the external register records:

- candidate hash and contract/ledger hashes;
- one finite output and certificate per predicate;
- aggregate `GV-PASS` or `GV-NONPASS`;
- first nonpass by fixed predicate ID order, plus all predicate results for
  audit (not for ranking);
- exactly `NO REPAIR SUGGESTION — ID CLOSED IF NONPASS`;
- zero credit and no-fill/no-transfer status.

The register contains no score, rank, naturalness judgment, scientific gate,
or suggested definition.

### S8 — `LAYER1_ON_GV_PASS_ONLY`

Only `GV-PASS` candidates receive the unchanged P1 Layer-1 scientific fatal
screen. GV-nonpass is not a Layer-1 verdict, theorem falsity, collision,
standardness, or parent/domain exhaustion. Layer 1 retains all existing gates,
including semantic access/assumption drift, standardness, collision,
centrality, bypass, theorem drift, and any semantic circularity beyond the
declared dependency graph.

### S9 — `LAYER2_UNCHANGED`

Only Layer-1 survivors enter the existing eight-level lexicographic selector.
Q1 adds no criterion, score, tie-break, protection, or replacement.

### S10 — terminal or separately authorized boundary

Every existing zero/no-credit, child, eligibility and later-approval rule
remains unchanged.

## 3. Output and failure semantics

### Individual descriptor outcomes

- `GV-PASS — NO SCIENTIFIC CREDIT — PROCEED TO LAYER 1`
- `GV-NONPASS — <PREDICATE-ID> — ID CLOSED — ZERO CREDIT — NO FILL RIGHT`

An instance-level parse ambiguity, missing declaration, or mechanically
incomplete certificate is `GV-NONPASS`, never default pass.

### Systemic outcomes

The phase is blocked before any scientific screen if a parent/contract/ledger/
manifest hash mismatches, the declared predicate version is unavailable,
different deterministic replays disagree, raw bytes changed, GV output existed
before S5, or the validator cannot apply its frozen grammar uniformly. Label:

`Q1 SYSTEM BLOCK — NO LAYER 1 — NO REPAIR UNDER CURRENT PHASE`

A systemic block does not reopen generation.

## 4. Seal-order audit

For every timestamp/hash record the verifier checks this strict partial order:

```text
parent < charter+contract < candidate hashes < raw manifest
       < GV run completion < GV register < Layer 1 < Layer 2
```

Filesystem timestamps corroborate but do not replace content hashes and
manifest references. Any missing or cyclic predecessor relation blocks the
phase.

## 5. Explicit value claim

GV-failed IDs still consume preallocated slots. Q1 does not recover capacity
or eliminate garbage-slot consumption. Its only prospective process claims
are: the frozen contract is known before first-pass authorship; malformed and
scientific deaths receive distinct reproducible records; and responsibility
for missing declarations becomes auditable. No claim about survivor rate or
scientific value is permitted.

