# Reference-After-First-Pass Release Rules

## Freeze Record

- Freeze time: `2026-08-24 19:06:35 +08:00`
- Status: `FROZEN — BOTH REFERENCE GATES CLOSED`

## Physical Isolation

M and S reference packages must be staged and archived under a directory physically separate from all blind-package staging and outputs. They may not be embedded in, linked from, or named in a blind archive.

## Individual Gates

- Auditor M reference gate opens only after the project receives M’s genuine, dated, signed/authenticated, independently formed first-pass issue list and verifies the required identity, expertise, conflict, H1-H12, derivation, issue, and overall-verdict fields.
- Auditor S reference gate opens only after the project receives S’s genuine, dated, signed/authenticated, independently formed first-pass issue list and verifies the required identity, expertise, conflict, source-version, theorem-mapping, collision, novelty/significance, issue, and overall-verdict fields.
- M’s return cannot open S’s gate; S’s return cannot open M’s gate.
- AI-generated, rewritten, summarized, or prefilled material cannot open either gate.
- General-field reviewers have no reference stage.

## H2 Release State

No genuine human first-pass return is present during H2 package creation. Therefore both gates remain:

`CLOSED — DO NOT DISTRIBUTE`

Creating and hashing a reference ZIP is not a release.
