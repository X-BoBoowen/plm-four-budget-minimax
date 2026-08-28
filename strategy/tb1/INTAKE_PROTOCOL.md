# TB-1 Intake Protocol

**Freeze time:** `2026-08-10T21:41:26.3418049+08:00`  
**Observation state:** no TB-1 query/result/full text observed.  
**Status:** `FROZEN BEFORE SOURCE ACQUISITION`

## Evidence hierarchy

1. Exact theorem text and assumptions in an allowed primary full-text version.
2. Official venue metadata and source-author limitation/restriction text.
3. Cited or forward primary theorems under field-level comparison.
4. Abstract/title metadata only for lead triage.
5. Search snippets only as locators; never theorem evidence.

Search non-hit, failed pages, inaccessible PDFs, timeouts, and solver or parser
failure have no scientific meaning.

## Frozen execution order

1. Verify authority hashes, zero active state, and absence of TB-1 content.
2. Freeze and hash the six strategy files and the search protocol before any
   external query.
3. Execute discovery batches `B01`–`B12` in exact order. Complete the current
   batch before applying a stop cap.
4. Deduplicate title/abstract leads mechanically; the earliest batch/query/
   result position controls.
5. Open primary full texts in lead order until a stop cap; extract no more than
   six theorem leads. No fatal judgment occurs during acquisition.
6. Identify provisional Source Objects solely by whether the exact 12 fields
   can be completed without inventing a model, assumption, conclusion, or
   access rule.
7. For up to the first three such provisional objects, instantiate the frozen
   collision templates mechanically from exact source strings and run at most
   one collision batch per object.
8. Before any fatal screen, apply the frozen pre-freeze duplication rule and
   simultaneously write all remaining complete objects plus a byte manifest.
9. Audit pairwise distinctness and then apply gates `G1`–`G10` in order per
   frozen object. Record the first fatal gate and stop favorable analysis.
10. Compare survivors with null; select zero or one.
11. Write the red team and final terminal. Update `DECISION_LOG.md`; update
    `PROJECT_STATE.md` last; then perform read-only verification.

## Lead and object rules

A title/abstract lead is not an object. A theorem lead requires an exact
theorem/lemma number, exact version, theorem fields, and source-local assumption
boundary. A complete Source Object requires every one of the 12 frozen
scientific fields and administrative bibliography fields before freeze.

Unused IDs are unallocated. Failed leads do not consume `TB1-S0x` IDs. Fewer
than three complete objects, including zero, is valid. There is no replacement,
refill, repair, split, merge, or cross-slot transfer after simultaneous freeze.

## Frozen pre-freeze duplication rule

Two provisional objects are duplicates if all four match after literal field
normalization: theorem lineage, learner/access interface, challenged assumption
mechanism, and positive/negative central certificate. Keep only the earlier
discovery-order provisional object before simultaneous freeze. Domain or
notation changes do not create distinctness. This rule is applied before any
fatal result is observed and may not be revised afterward.

## Fatal-screen discipline

The gate order is exactly `G1` source identity, `G2` ML regime consequence,
`G3` native interface, `G4` one-boundary discipline, `G5` collision, `G6`
nonstandardness, `G7` shared positive/negative bridge, `G8` finite
representativeness, `G9` natural negative side, and `G10` paper floor. First
failure yields `SOURCE KILL — ZERO CREDIT`.

## Null and selection rule

Zero survivors selects null. One survivor must still strictly dominate null.
With multiple survivors, exactly one may be selected only when it has uniquely
higher expected research value on paper-floor probability, one-breakthrough
credibility, depth, collision density, realism, finite representativeness,
CPU/symbolic fit, and strongest Reviewer-2 sentence. Tie, incomparability, or
need for further science selects zero. Prestige, difficulty, author rhetoric,
search non-hit, sunk reading cost, and slot scarcity are inadmissible.

## Amendment rule

Only append-only, semantics-preserving syntax corrections are legal. Every
amendment must state time, defect, exact byte correction, and whether any result
had been observed. No scientific or allocation rule may change.

