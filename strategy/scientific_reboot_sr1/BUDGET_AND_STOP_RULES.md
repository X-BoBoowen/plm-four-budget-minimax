# SR-1 Budget and Stop Rules

**Freeze time:** `2026-08-10T14:48:46.8337203+08:00`

## 1. Hard budgets

| Unit | Per stratum | Phase-wide |
|---|---:|---:|
| Primary full texts opened | at most 8 | at most 56 |
| Preliminary external-problem records | at most 2 | at most 14 |
| Frozen Q1–Q3 query executions | exactly 3 unless technical failure | exactly 21 unless technical failure |
| Technical rerun | at most 1 per failed/truncated query | no semantic expansion |
| Portfolio survivors | not a quota | at most 3 |

Q4 uses at most three frozen collision strings per admitted preliminary
candidate. Citation and version inspection must stay within the phase-wide
full-text budget.

## 2. Counting rules

- A primary identity counts once across mirrors and versions; opening a
  materially revised later version for collision audit is logged but does not
  create a new source identity unless it is a separate paper.
- A search-result page, abstract-only listing, blog, or survey lead does not
  count as an opened primary full text and cannot support a candidate.
- A preliminary record is created only after the explicit statement and exact
  locus are verified in full text.
- An item killed at a fatal gate still consumes its record slot; no replacement
  is owed.

## 3. Stratum stop rules

Stop a stratum at the earliest of:

1. eight primary full texts have been opened;
2. two preliminary records have been admitted;
3. all Q1–Q3 queries and the promising primary leads they expose have been
   resolved without a qualifying statement;
4. remaining leads are duplicates, secondary-only, outside the time rule, or
   fail E1 on the accessible primary text; or
5. source access/evidence integrity makes further conclusions unreliable.

Zero records is valid and has no scientific meaning.

## 4. Candidate stop rules

Apply E1–E10 sequentially. Stop at the first fatal failure and record it. Do
not spend Q4 or later-audit budget after an earlier fatal gate unless the extra
read is needed to document that gate accurately. A direct resolution closes
immediately. An inconclusive collision search makes the item not adoptable.

## 5. Phase stop rules

Stop SR-1 when any of the following occurs:

- all seven strata have completed under their stop rules and every admitted
  candidate has a terminal audit;
- 56 primary full texts or 14 preliminary records are consumed;
- authority, source identity, exact-locus, query-log, or cutoff integrity fails
  and cannot be corrected without changing scientific rules; or
- the only remaining work would be prohibited proof, formulation repair,
  theorem generation, kernel design, or experiment.

Budget exhaustion is not evidence that no open problem exists.

## 6. Portfolio/null decision

Only candidates passing E1–E10, faithfulness, qualified forward-collision, and
historical distinction enter the lexicographic selector in `SCAN_PROTOCOL.md`.
No score is computed. If none passes, retain null. If one to three pass, retain
exactly those. If more than three pass, use the frozen lexicographic order; an
unbroken boundary tie that would exceed the cap excludes all tied candidates.

## 7. Legal terminal and no automatic continuation

Exactly one SR-1 terminal from `SCAN_PROTOCOL.md` is recorded. Completion does
not authorize a kernel, proof, experiment, Idea, Program, paper, successor
phase, or P1 reactivation. No terminal automatically triggers its possible
next action.

