# TB-1 Frozen Budget and Stop Rules

**Freeze time:** `2026-08-10T21:41:26.3418049+08:00`  
**Observation state:** no TB-1 search result/full text observed.  
**Status:** `FROZEN — NO EXPANSION`

## Hard caps

| Resource | Frozen cap |
|---|---:|
| Semantic search batches | `15` total: `12` discovery + at most `3` collision |
| Exact queries | `48`: `36` discovery + at most `12` template-instantiated collision |
| Title/abstract leads retained | `24` |
| Primary full texts opened | `12` |
| Theorem-level extracted leads | `6` |
| Complete frozen Source Objects | `3` |
| Selected object | `1` |
| Proof/probe/counterexample/symbolic/experiment budget | `0` |

The caps are maxima, never quotas.

## Earliest-stop rules

Finish the currently submitted semantic batch, then stop acquisition at the
earliest of:

1. all `B01`–`B12` discovery batches executed;
2. 24 retained unique title/abstract leads;
3. 12 primary full texts opened;
4. 6 theorem-level leads extracted;
5. three complete, pairwise-pre-deduplicated provisional Source Objects are
   available and their mechanically required collision batches are complete;
6. all remaining retained leads are ineligible or inaccessible under the
   frozen frame, with no unused lead preceding them in discovery order.

Collision batches are run only for provisional complete objects, at most one
batch/four queries per object. An unused collision allowance disappears; it is
not reassigned. Page failure, sparse results, collision, or absent objects do
not add budget or reopen an earlier slot.

## No-replacement semantics

Once simultaneously frozen, an object that fails any gate consumes its ID and
cannot be replaced, repaired, split, merged, or transferred. Unused IDs remain
unallocated and are not tombstones. Search or screen non-hit is not a positive
certificate. Cap exhaustion without a legal selected object returns to null
with zero scientific credit.

## Zero execution budget

No theorem proof, proof probe, counterexample search/construction, code,
symbolic enumeration, solver call, numerical experiment, or ML experiment is
allowed even if an object survives.

## Amendment rule

Budgets and stops cannot change. Syntax-only amendments must be append-only,
semantics-preserving, timestamped, and disclose observation state. Hash is
recorded in `DECISION_LOG.md`.

