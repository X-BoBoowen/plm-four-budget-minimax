# H2 Controlling Artifacts

## Freeze Record

- Freeze time: `2026-08-24 19:06:35 +08:00`
- Status: `FROZEN EXPECTED-AUTHORITY SPECIFICATION — VERIFICATION REQUIRED BEFORE STAGING`

## Controlling Manuscripts

| Artifact | Required SHA-256 | Authorized use |
|---|---|---|
| Candidate-C2 compiled PDF | `A7372F5436DC2EA48F1A6499D9908FEEB9CACB604CD403CAF537E52735E20E49` | Sole manuscript PDF for all new blind packages |
| Master-R4 compiled PDF | `EC9AF4EF9701863D397B0A2A7C57B1BD0E49233536EB55FB21B0F7D04E197229` | Authority verification only; not a blind-package substitute |

The exact filesystem paths must be resolved from controlling project records. A same-named file with a different hash is not authorized.

## Protected Read-Only Classes

- Candidate-C2 sources and compiled artifacts.
- Master-R4 sources and compiled artifacts.
- Canonical bibliography.
- H0 and H1 files and packages.
- Candidate-C1-R1 packages and their reference-stage counterparts.
- K3-R1 and K5-K11 proof assets.
- Existing source PDFs and literature records.
- Existing validation scripts and proof certificates.

## Authority Gate

Before content staging, record a SHA-256 baseline for every protected file copied or relied upon. Candidate-C2 and Master-R4 must match the required hashes exactly. Any unexplained mismatch, missing controlling artifact, or mutation selects:

`CONTROLLING-ARTIFACT OR AUTHORITY DRIFT`

## Derivative Boundary

A staged copy or portable derivative is not authoritative. It must be labeled as a handoff copy, linked to one source path and source SHA-256 in the provenance ledger, and may differ only by frozen portable-sanitization transformations.
