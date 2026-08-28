# Phase 1R9 Historical-Exclusion Snapshot Protocol

**Status:** `FROZEN — BEFORE FAMILY CLASSIFICATION`  
**Protocol freeze time:** `2026-08-10T01:19:01.3000368+08:00`  
**Snapshot cutoff time:** `2026-08-10T01:18:22.7573013+08:00`

This protocol governs a fact-only historical-lineage snapshot. It does not authorize a domain frame, literature search, research generation, scientific re-evaluation, or Phase 1R9 intake execution.

## 1. PI authorization

> `AUTHORIZE PHASE 1R9 HISTORICAL-EXCLUSION SNAPSHOT — NO DOMAIN FRAME OR RESEARCH AUTHORIZED`

The PI instruction attachment has SHA-256
`FF38C87182F10B25FB2B82C06E6E710AC1912735B3A1EA2AEB823D7797508BB3`.

## 2. Authority inputs and hashes

| Authority input | SHA-256 |
|---|---|
| `strategy/phase1r9/PHASE_IDENTITY.md` | `F6D33A9E6F703004F1F438D873983E49EDE0107D268B364F18CC6183815D31F7` |
| `strategy/FINAL_STRATEGY.md` | `795F86E82EF4A73811242C360232D2B0107134635DBB8D410E8D5CE946AF3A5C` |
| `strategy/S3_P2_AMENDMENT.md` | `4714CEF1D3DDCBBD4369C4FD5D7A3087F14709B7E65E6BA7568178DBE8722CEF` |
| `strategy/P1_INTAKE_GOVERNANCE.md` | `00324DA5A3E8DA550D223D9D78AF27D63F931D3A4AD677DB3CB53D0E0FBA29DD` |
| canonical 11-file `strategy/p1_design/` tree | `B4D01A7DAB8F4BF27EFA46A2CCF54D2D31E324C7A65407E2864F4535C60ED83B` |
| `review/P1_DESIGN_RED_TEAM.md` | `261F49DEE1B1F3B7C777CC12776F0DA89CC811BD2751650BC9804B47456682E9` |
| pre-protocol `DECISION_LOG.md` | `29F4F6F3F1AA0FF2AC0CFAF3B5EE0C9927D490E8A7156EECD81F4ECD99567511` |
| pre-protocol `PROJECT_STATE.md` | `21B051D963340D0E57B97E9E394156F9951288BE5ACF2AB14F0DA8EA77976238` |

All expected authority hashes matched before freeze. An unexplained mismatch would have required
`PHASE 1R9 HISTORICAL SNAPSHOT BLOCKED — AUTHORITY/HASH MISMATCH`; none occurred.

## 3. Frozen input set and canonical tree algorithm

The input set is exactly the regular files present at or before the cutoff under:

- `ideas/` — 22 files;
- `programs/` — 31 files;
- `strategy/` — 95 files, including the Phase 1R9 identity but preceding this protocol;
- `literature/` — 71 files;
- `theory/` — 0 files;
- `review/` — 17 files, preceding the Phase 1R9 snapshot red team;
- root files `LESSONS_FROM_G07.md`, `DECISION_LOG.md`, and `PROJECT_STATE.md` — 3 files.

Total input files: `239`. Total input bytes: `2,333,417`. UTF-8 text lines across Markdown/BibTeX inputs: `34,516`. Read errors: `0`.

Files created by this snapshot round are excluded by cutoff and path. No later file can enter the frozen input merely because it lies under an included directory.

For each input file, compute its byte-level SHA-256 and form the row
`workspace/relative/path=UPPERCASE_SHA256`, using forward slashes. Sort rows ordinally, join with a single UTF-8 newline and no final newline, then compute SHA-256 of the joined bytes.

**Canonical input-tree SHA-256:**
`F3F98C507E15A3F3D3E2F4C6E37E742C7026707C10C4FD026183F7012FD078EA`.

## 4. Family normalization rule

A canonical family is the smallest historical scientific or process lineage for which the following are materially stable:

1. native interface;
2. target;
3. mathematical object/mechanism;
4. exact uncertainty;
5. quantifier structure;
6. fatal or allocation-stop scope; and
7. authoritative scientific-disposition scope.

The eight-axis comparison in §7 is used to test identity, but no single axis is decisive. A change of broad topic label, application story, noncore constant, notation, theorem direction, or probe-type wording does not create a new family when the core interface/target/mechanism/fatal gate remains the same. A new family is not inferred merely because one axis differs. Ambiguous adjacency is preserved as a warning rather than forced identity.

Administrative IDs `R9-HX-*` are assigned only after normalization, in stable evidence order. They carry no research or novelty meaning.

## 5. Five exclusive primary statuses

Each family receives exactly one primary status.

### 5.1 `HARD SCIENTIFIC EXCLUSION`

Use only when authoritative history records an exact scientific fatal result: direct collision; proved falsity/counterexample; hidden oracle or nonobservable target; quantifier contradiction; exact-object invalidity; standard mathematics; assumption destroying native meaning; completed formal kill; or an equivalent witnessed fatal gate. The exclusion covers only the decided exact object and equivalent reformulations, never the broad field by default.

### 5.2 `EXACT-LINEAGE NO-REVIVAL — PROCESS/ALLOCATION ONLY`

Use for inconclusive/no-credit park, cap exhaustion, null allocation, possible premature close, process drift, failure to construct, search/proof non-hit, zero portfolio, or selected-child budget death. The exact lineage cannot silently return, but neither proposition falsity nor domain worthlessness follows.

### 5.3 `INACTIVE PARENT — NOT SCIENTIFICALLY EXHAUSTED`

Use for frozen parents made inactive by one-child selection, no selected child, no probe, or phase budget. Record the exact no-reopen parent, the child-level failure scope, the absence of parent/domain exhaustion, and prohibited inferences. The six Phase 1R8 frozen parents must be treated under their authoritative postmortem scope rather than upgraded from zero portfolio to hard death.

### 5.4 `ADJACENT COLLISION/REOPENING WARNING`

Use when a family shares a mechanism, interface, target, or theorem community with a historical lineage but exact identity is not established. A warning requires targeted future comparison and cannot independently trigger a kill.

### 5.5 `GOVERNANCE-ONLY / NOT AN EXCLUSION`

Use for protocols, templates, hash manifests, process audits, strategy amendments, phase identity, and governance configurations. These records do not participate as scientific identity evidence.

No secondary label may contradict the primary status. Cross-references and boundary warnings are allowed.

## 6. Merge and split rules

Merge only when native interface, target, mechanism, fatal/stop scope, quantifier structure, and scientific-disposition scope all agree materially. Common field, paper, keyword, model family, or historical round is insufficient.

Split whenever any of the following differs materially:

- parent versus selected child;
- positive route versus a falsifier attacking another proposition;
- scientific kill versus process-only park;
- standard special case versus unresolved broad parent;
- exact collision versus adjacent collision risk;
- scientific object versus later governance/process audit;
- same topic with different native access, target, mechanism, quantifier order, or disposition scope.

When merge is uncertain, keep families split and add an adjacency cross-reference. Family count is never optimized.

## 7. Eight-axis comparison fields

Every scientific or process lineage is compared on:

1. ML problem;
2. learner input;
3. unavailable information;
4. target;
5. mathematical object;
6. exact uncertainty;
7. native falsifier; and
8. closest theorem community.

The snapshot must also record feedback/interaction, assumptions, quantifier order, compute/oracle model, fatal/stop mechanism, boundary, child-versus-parent scope, prohibited reformulations, explicitly unexcluded space, prohibited inference, future comparison requirement, and local evidence citations. Unknown or unrecorded fields remain explicit `UNKNOWN / NOT RECORDED`; they are never reconstructed from plausibility.

## 8. Over-exclusion controls

1. Broad domain names are never exclusions.
2. A child death does not exhaust a parent.
3. A park/inconclusive/non-hit does not become theorem falsity.
4. `NO PROGRAM CLEARS` does not make a domain impossible.
5. `NO LEGAL PROBE TYPE` does not automatically falsify the proposition.
6. Standard/routine status excludes only the exact local formulation and equivalent reductions.
7. Direct collision does not extend to an adjacent mechanism or changed interface without identity evidence.
8. Process drift and premature-close findings remain process-only.
9. One differing axis does not certify novelty; multiple matching axes do not by themselves prove identity.
10. P1 governance, S3-P2, phase identities, protocols, and audits cannot be scientific exclusions.
11. No snapshot rule may strengthen S3-P2/P1 scientific gates.

Any violation requires split/relabel before freeze; it cannot be excused by compactness.

## 9. Omission controls

1. Inventory every frozen input file and preserve the canonical tree hash.
2. Extract historical IDs and named terminal states from ideas, programs, strategy, literature ledgers, reviews, G07 lessons, decision log, and project state.
3. Map every critical boundary named by the PI: G01/G02; all G07 objects; R4-O01; R5-O01–O06; R6-P01; Round 7 mapping/synthesis; SRD-2 process findings; R8 O01–O07, U01/U02/U04/U05/U06/U07, E06 and postmortem; P1 design/adoption; and all earlier killed/collision Ideas.
4. For each extracted scientific ID, record one family mapping or an explicit governance/source-only reason for no scientific family.
5. Check aliases, renamed descendants, parent-child edges, duplicate family membership, unmapped required IDs, and input files not represented by evidence provenance.
6. Keep source ledgers and repeated state summaries as evidence, not duplicate scientific families.

An unmapped required boundary blocks successful freeze. Search absence is never novelty evidence.

## 10. Ambiguity semantics

Ambiguous identity or boundary is labeled `ADJACENT COLLISION/REOPENING WARNING`, `UNKNOWN / NOT RECORDED`, or an explicit unresolved-boundary note. It cannot be promoted to hard exclusion by majority of axes, reviewer suspicion, convenience, or family-count pressure. Warning means a future Object must make a field-level comparison under a separately authorized phase; it does not authorize that comparison now.

## 11. Amendment rule

After this protocol hash is recorded, scientific/classification rules, status definitions, merge/split criteria, eight axes, controls, input cutoff, and terminal states are immutable. A clerical correction must be append-only, state before/after hashes and time, and change no classification meaning. Any material post-observation change blocks this round and requires new PI authority. No family count or result can justify amendment.

## 12. Frozen red-team tests

The final red team must give attack, evidence, verdict, and repair/stop consequence for all:

1. broad-domain over-exclusion;
2. process finding inflated into science;
3. child death treated as parent exhaustion;
4. park converted to kill;
5. inconclusive converted to false;
6. direct collision expanded to a neighborhood;
7. standard microcase expanded to a nonstandard parent;
8. alias omission enabling revival;
9. unrelated families merged by keyword;
10. same lineage split by superficial differences;
11. R8 zero portfolio interpreted as four dead domains;
12. P1 design treated as scientific exclusion;
13. unclear boundary forced into hard classification;
14. historical-file omission;
15. rule modification after snapshot results;
16. family-count Goodharting;
17. future Object killed only for sharing a field;
18. future Object treated as new only because one axis differs.

An unresolved hard over-exclusion or omission error blocks freeze. A documented ambiguity with warning semantics may survive.

## 13. Legal terminal states

Success:

`PHASE 1R9 HISTORICAL-EXCLUSION SNAPSHOT FROZEN — DOMAIN/SEARCH FRAME NOT AUTHORIZED`

Failure:

`PHASE 1R9 HISTORICAL SNAPSHOT BLOCKED — [exact reason]`

Neither terminal authorizes a domain/query/source frame, literature search, Object generation, descriptor generation, probe, theorem, proof, experiment, Idea, Program, paper, or intake execution.
