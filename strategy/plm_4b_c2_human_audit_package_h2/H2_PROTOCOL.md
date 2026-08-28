# PLM-4B-C2-HUMAN-AUDIT-PACKAGE-H2 Protocol

## Freeze Record

- Phase: `PLM-4B-C2-HUMAN-AUDIT-PACKAGE-H2`
- Freeze time: `2026-08-24 19:06:35 +08:00`
- Freeze status: `FROZEN BEFORE H2 PACKAGE-MATERIAL INSPECTION OR PACKAGING`
- Observation state at freeze: the H2 authorization text was read; only project-root, `DECISION_LOG.md`, and `PROJECT_STATE.md` existence was checked. No Candidate-C2 package material, old package content, proof packet, source text, or human form was inspected or staged.

## PI Decision

`ACCEPT PLM-4B-NOVELTY-SIGNIFICANCE-R1 TERMINAL A — ICLR PAPER FLOOR PASSES`

Formal status remains:

`90% — CORRECTED MASTER AND CANDIDATE COMPILED; FRESH INDEPENDENT HUMAN REVIEW PENDING`

No percentage increase is authorized by packaging.

## Scope

This phase may only create Candidate-C2/Master-R4 external human-audit handoff materials. It may not perform an audit, simulate a human, modify scientific content, release a reference package, upload, submit, or change the manuscript, proofs, or bibliography.

## Ordered Execution

1. Freeze the eight H2 control files and record their SHA-256 values.
2. Resolve and hash controlling/protected artifacts; stop on unexplained drift.
3. Inventory old packages without altering them and mark their distribution status only in the supersession evidence.
4. Stage M, S, and G blind packages independently.
5. Stage M and S reference-after-first-pass packages in a physically separate closed tree.
6. Generate portable derivatives only under the frozen sanitization rules, with provenance.
7. Build per-package manifests and ZIPs independently.
8. Fresh-extract and verify each ZIP independently.
9. Update `DECISION_LOG.md`.
10. Update `PROJECT_STATE.md` last, then perform read-only acceptance checks.

## Success Criteria

- All five requested ZIPs exist and their SHA-256 values are recorded.
- All ZIP entry names are relative, normalized, and traversal-free.
- All extracted bytes match the in-package manifests.
- The three blind packages contain the controlling Candidate-C2 PDF, role-appropriate neutral materials, blank forms, and the human-only notice.
- Blind packages contain no internal verdict, old correction history, expected answer, old score, project identity, or reference-stage content.
- M and S reference packages are physically isolated, marked closed, and not released.
- Candidate-C2, Master-R4, canonical bibliography, proof assets, and old packages remain byte-identical.
- Human-review credit and completed human-form counts remain zero.

## Failure Policy

No failure may be silently repaired after a package has been declared passing. A detected failure requires regeneration followed by a complete fresh verification before terminal selection. Unexplained protected-artifact drift immediately selects Terminal C.

## Amendment Rule

This protocol is immutable after freeze. A necessary procedural clarification must be appended in a separately hashed amendment stating the time, reason, and evidence already observed. Terminal thresholds and human-credit rules may not be relaxed.
