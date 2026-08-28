# PLM-4B-P1-C4-REVISION-R0 revision protocol

Status: `FROZEN BEFORE MANUSCRIPT EDITING`  
Freeze time: `2026-08-26T13:21:06.5100365+08:00`  
Observation state: controlling A0 records and protected source trees have been read; no Master-R6 or Candidate-C4 manuscript result has been created or observed.

## PI authority

1. `ACCEPT PLM-4B-C3-AI-SECOND-PASS-SYNTHESIS-A0 TERMINAL A — SECOND-PASS SUPPORTS BOUNDED C4 REVISION; NO MAJOR CORRECTNESS DEFECT`.
2. `AUTHORIZE P1 — BOUNDED POSITIONING REVISION AND LOCAL DEFINITION REPAIR FOR A NEW MASTER/CANDIDATE-C4 PAIR`.

P2 scientific extensions, H2 reference packages, external review, upload, submission, and public release remain closed.

## Success criteria

Terminal A requires all of G1--G9: protected hashes match; C4-01--C4-09 are implemented without scientific drift; Master-R6 is the sole scientific editing source; Candidate-C4 is derived from it; regression, source, build, citation, anonymity, visual, figure-reproduction, page, and equivalence gates pass; substantive Candidate main text does not exceed nine pages.

## Execution order

1. Rehash controlling inputs and freeze this protocol set.
2. Record the freeze in `DECISION_LOG.md`.
3. Copy Master-R5 to Master-R6.
4. Apply only the changes registered in `ALLOWED_CHANGE_MANIFEST.md`.
5. Verify Master-R6 completely.
6. Derive Candidate-C4 from the verified Master-R6 scientific bundle.
7. Verify Candidate-C4 and Master/Candidate equivalence.
8. Write internal audits and gate adjudication.
9. Update `CLAIM_LEDGER.md`, `DECISION_LOG.md`, and finally `PROJECT_STATE.md`.
10. Perform read-only final verification; no post-state writes are allowed.

## Master-first derivation rule

Master-R5 is copied byte-for-byte into a new Master-R6 tree before any scientific edit. Every authorized scientific prose or definition change is made only in Master-R6. Candidate-C4 is then copied from the verified Master-R6 source bundle; only candidate-specific QA/provenance naming may differ. Conference packaging cannot delete, rewrite, or feed changes back into Master-R6.

## Verification set

- K0: scalar-Q target/range and splice tests.
- K1: existing scalar and exact lower-certificate regression tests.
- K2: joint-class/all-z upper tests.
- R0: existing production source/mutation gate.
- R1: `r1_validator.py`, source-integrity scanner, and correction regression suite.
- Fresh clean Tectonic builds, log scan, PDF geometry, page boundary, metadata, text-leak, and full render audit.
- Figure 1 isolated rerun and analytic-data/raster comparison.
- Registered-source and protected-input SHA-256 comparison.

## Failure stop

Any unexplained protected hash drift triggers Terminal C. Any theorem/source/attribution drift triggers Terminal C. A page or scientific conflict that cannot be resolved within the frozen manifest triggers Terminal B. No manifest expansion, scientific improvisation, P2 pivot, or external blind review is allowed after results are observed.

## Amendment rule

The frozen documents are immutable. A necessary correction must be appended as a dated amendment that states the reason, the affected rule, and whether manuscript/build/test results had already been observed. No amendment may relax a terminal gate.

