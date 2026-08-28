# One-Shot Generative-Validity Contract

**Status:** `PROPOSED / NONAUTHORITATIVE / CORE-FREEZE INPUT`  
**Canonical label:**
`POST-RAW-FREEZE / PRE-LAYER1 GENERATIVE-VALIDITY CHECK`

## 1. Contract parties and inputs

The contract binds the future phase controller, generator, and GV validator.
The validator's complete inputs are:

1. frozen parent bytes/path/hash;
2. frozen generation charter containing this contract and predicate-ledger
   hashes;
3. frozen raw batch manifest;
4. every actual descriptor byte/hash referenced by that manifest;
5. no fatal-screen, selector, result, author, venue, prestige, truth, novelty,
   expected-yield, or paper information.

If any input is mutable, mismatched, missing, or supplemented, the system
blocks. No descriptor-level default pass exists.

## 2. Generator covenant

- All actual descriptors are authored once under the known contract.
- No GV engine/output or equivalent structured predicate report is available
  before raw batch seal.
- All actual candidate bytes and the complete raw inventory freeze before GV.
- The same generation context observes no GV verdict from any ID.
- A nonpass ID is closed with zero credit and remains a consumed preallocation.
- No edit, completion, rerun, replacement, refill, transfer, new ID, alternate
  formulation, or successor contract follows a result.

## 3. Validator covenant

The validator runs the frozen predicates in ascending ID order and returns only
finite categorical results and evidence pointers. It may:

- parse the exact 24-field order/disposition and fixed substructures;
- compare strings, hashes, IDs, field/locus existence, declared types,
  signatures, arities, quantifier bindings, dimensions, access/assumption tags,
  dependency edges and claim/mechanism references;
- compute finite graph closure and acyclicity.

It may not:

- evaluate truth, falsity, feasibility, standardness, collision, centrality,
  bypass, novelty, importance, proof promise, theorem drift as a scientific
  judgment, source adequacy/prestige, naturalness, triviality, selector value,
  or expected yield;
- infer a missing declaration from surrounding prose;
- decide semantic circularity not represented by the declared graph;
- prove totality, metric/equivalence axioms, exhaustiveness, measurability or
  scientific assumption realism;
- suggest, synthesize, rank, or display a repair.

## 4. Predicate result algebra

Each predicate returns exactly one:

- `PASS(<certificate>)`;
- `NONPASS(<finite-reason-code>, <field/byte evidence>)`;
- `INSTANCE-INCONCLUSIVE(<parse-or-declaration evidence>)`.

`INSTANCE-INCONCLUSIVE` aggregates to GV nonpass and closes that ID. It does
not mean scientific uncertainty. A predicate-definition ambiguity, replay
disagreement, unavailable frozen grammar, or contract inconsistency is not an
instance outcome; it is `SYSTEM-BLOCK` for the entire phase.

Aggregate rule:

```text
GV-PASS iff every predicate returns PASS.
GV-NONPASS otherwise, with the first result by frozen predicate-ID order.
```

All predicate outputs are retained, but no count or severity is a score.

## 5. Certificates

A pass certificate contains predicate ID/version, input hashes, canonical
parsed tokens/rows relevant to that predicate, and deterministic replay digest.
A nonpass certificate contains the same plus only the failed rule and exact
field/byte evidence. It must end:

`NO REPAIR SUGGESTION — ID CLOSED — ZERO CREDIT — NO FILL RIGHT`.

Two independent auditors given the same frozen inputs, grammar and hash
convention must reproduce the same categorical outputs and evidence digest.

## 6. Outcome independence and blindness

The canonical representation removes descriptor title and ignores topic,
author, source venue, prestige, expected result, truth labels, collision labels,
Layer-1 labels and selector information. Consistent bijective renaming of
nonreserved symbols/IDs leaves every result unchanged. Only fixed field
numbers, reserved category tags, declared references, graphs and signatures
matter.

## 7. GV/Layer-1 boundary

GV answers only: “Are the frozen declarations closed and mutually consistent
under their own explicit provenance graph?” It does not answer: “Is this a
scientifically legal, natural, nontrivial, central, nonstandard, uncollided,
true, feasible or promising uncertainty?”

In particular:

- a bizarre but fully declared total local metric must pass GV;
- a fully formed standard/collided/false/noncentral claim must pass GV;
- a syntactically acyclic but semantically circular claim must pass GV;
- an inherited provenance row whose path/hash/locus exists passes the
  mechanical inheritance check even if Layer 1 later finds semantic drift;
- descriptor-local definitions do not need source endorsement, but Layer 1 may
  find that one is actually an added assumption/access/instance restriction.

## 8. Crash and authority policy

- candidate-specific malformed input: deterministic GV nonpass;
- validator process crash with no complete register: system block;
- parent/contract/ledger/raw-manifest hash mismatch: system block;
- nondeterministic replay: system block;
- system block after raw seal: no generation reopening and no Layer 1;
- ambiguity in scientific meaning: outside GV and passed to Layer 1 if all
  formal predicates pass;
- ambiguity in the frozen predicate itself: system block and Q1 design failure,
  not expert completion.

## 9. Nonclaims

GV pass gives zero truth, novelty, centrality, standardness, feasibility,
proof, selection, allocation or scientific credit. GV nonpass does not falsify
a proposition or exhaust a parent/domain. Q1 does not save a K slot, increase
future quality/yield, or repair Phase 1R9.
