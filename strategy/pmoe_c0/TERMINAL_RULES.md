# PMOE-C0 Frozen Terminal Rules

**Status:** `FROZEN — PRE-NEW-EXTERNAL-PAPER / PRE-VERDICT`  
**Freeze time:** `2026-08-11T18:01:43.7004387+08:00`

Exactly one terminal is permitted:

1. `BLOCKED — AUTHORITY OR EVIDENCE FAILURE`
2. `KILL — SOURCE DOES NOT SUPPORT THE CLAIMED PMOE GAP`
3. `KILL — DIRECT OR EQUIVALENT THEOREM COLLISION`
4. `KILL — PMOE SOURCE GAP REQUIRES MULTIPLE INDEPENDENT BRIDGES`
5. `KILL — DISTINCT BUT BELOW ICLR PAPER FLOOR`
6. `PARK WITHOUT CREDIT — SOURCE GAP REAL BUT NO REPRESENTATIVE BOUNDED PROBE`
7. `PASS — PMOE SOURCE GAP ELIGIBLE FOR SEPARATE FORMULATION/PROBE EXECUTION DECISION`

## Sequential terminal gates

1. Authority/evidence integrity.
2. Exact source support and R4-C02 mismatch audit.
3. Direct/equivalent theorem collision.
4. One-bridge dependency cut, including universal-input transfer.
5. ICLR paper floor independent of the downstream sample-complexity corollary.
6. Representative bounded positive-kernel design and one-sided falsifier.

The first applicable fatal terminal controls. `PROBE_DESIGN.md` is created only if gates 1--5 pass and gate 6 can be fully specified. A probe non-design after otherwise passing gates yields `PARK WITHOUT CREDIT`.

## Progress

Progress remains `12%`. Only a `PASS` with a hostile-audited `PROBE_DESIGN.md` may record `ELIGIBLE FOR PI REVIEW TOWARD 20% — NOT YET APPROVED`. It does not itself change formal progress.

## Non-meaning

`PASS` does not mean true, novel, Idea, Program, proof, experiment, or paper. Any `KILL` is scoped to this exact source-gap research package and does not prove that all MoE theory or all pMoE dynamics are dead.

