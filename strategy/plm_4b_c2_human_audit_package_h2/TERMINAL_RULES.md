# H2 Terminal Rules

## Freeze Record

- Freeze time: `2026-08-24 19:06:35 +08:00`
- Status: `FROZEN — EXACTLY ONE TERMINAL REQUIRED`

## Terminal A

`CANDIDATE-C2 HUMAN-AUDIT PACKAGES SEALED — READY FOR GENUINE INDEPENDENT DISTRIBUTION`

Terminal A requires all three blind ZIPs and both closed reference ZIPs to exist and independently pass role content, blank-form, relative-path, traversal, portable-sanitization, PDF metadata, project-identity, manifest, SHA-256, and fresh-extraction checks. It also requires every protected artifact and old package to match its pre-staging hash baseline. Both reference gates remain closed.

## Terminal B

`C2 AUDIT-PACKAGE BLINDING, SANITIZATION, OR CONTENT FAILURE`

Terminal B applies when any requested package cannot meet its role boundary; contains identity, history, expected answers, old scores, or reference leakage; has a nonblank human form; has an invalid entry/manifest/hash; or fails fresh extraction.

## Terminal C

`CONTROLLING-ARTIFACT OR AUTHORITY DRIFT`

Terminal C applies on any unexplained controlling hash mismatch, missing authority, or mutation of a protected artifact or old package.

## Non-Credit and Status Rule

No terminal increases scientific or human-review credit. Formal progress remains `90% — CORRECTED MASTER AND CANDIDATE COMPILED; FRESH INDEPENDENT HUMAN REVIEW PENDING`.

## Post-State Rule

`PROJECT_STATE.md` must be the final project file written. All subsequent acceptance operations are read-only.
