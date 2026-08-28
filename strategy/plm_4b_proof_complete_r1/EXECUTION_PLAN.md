# Full Appendix and Source-Integrity Repair Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use
> `superpowers:executing-plans` to implement this plan task-by-task.  This
> workspace has no Git isolation layer; new R3/C1-R1 directories provide the
> required artifact isolation, and protected paths remain read-only.

**Goal:** Produce self-contained Master-R3 and Candidate-C1-R1 appendices that
recursively close the accepted theorem and pass source, build, PDF, and hostile
review gates.

**Architecture:** Treat the theorem as a recursive obligation DAG.  Import
internal proofs into new submission-visible lemmas, then derive Candidate-C1-R1
only from Master-R3.  A test-first linter supplies a reproducible D3 regression
and supports, but never replaces, mathematical auditing.

**Tech Stack:** LaTeX/Tectonic, Python 3.11/unittest, Poppler, pypdf, SHA-256.

**Spec:** `strategy/plm_4b_proof_complete_r1/PROTOCOL.md`

## Global constraints

- Protected R2/C1 and K3-R1/K5--K11 artifacts are immutable.
- No theorem, model, quantifier, title, abstract, story, or attribution change.
- Main text remains official ICLR 2027 and at most nine pages.
- `PROJECT_STATE.md` is written last.

### Task 1: Freeze and D3 regression

**Files:** governance files; `validation/plm_4b_proof_complete_r1/` lint and tests.

- [ ] Hash and freeze the eight governance files.
- [ ] Write tests asserting the old C1 fails for lone CR and literal lost-slash tokens.
- [ ] Run the tests against old C1 and record the expected RED result.
- [ ] Implement the minimal scanner and fixtures required for a deterministic report.

### Task 2: Recursive obligation inventory

**Files:** `PROOF_OBLIGATION_MATRIX.md`, import ledgers, theorem DAG.

- [ ] Expand E/I-upper/I-lower/S to leaf obligations.
- [ ] Read every named internal authority and map each obligation to exact text.
- [ ] Mark every leaf OPEN until new appendix text or an exact external transfer exists.

### Task 3: Upper proof import

**Files:** Master-R3 upper appendix modules.

- [ ] State the estimator, sample split, approximate minimizers, calibration programs, and denominator clipping.
- [ ] Prove empirical-process and calibration lemmas with explicit conditioning and constants.
- [ ] Prove O/R oracle inequalities, expectation lift, safe partition, fallback, selector, Borel implementation, uniformity, and Q1 lift.
- [ ] Run lint and a dependency-closure audit on the upper subtree.

### Task 4: Five lower proofs

**Files:** Master-R3 q/P/O/ab/M appendix modules.

- [ ] State each raw channel and public class.
- [ ] Prove model, budgets, exact variance, envelopes, M1, separation, common-reference, likelihood, Gram, mixture, TV, and Le Cam obligations.
- [ ] Prove caps, zero-budget, and all-n closure for each component.
- [ ] Prove maximum-only assembly and deterministic max-to-sum constants.

### Task 5: Manuscript derivation and integrity

**Files:** `paper/master_r3/`, `paper/iclr2027_candidate_c1_r1/`, integrity ledgers.

- [ ] Build Master-R3 from the new full appendix and unchanged scientific main text.
- [ ] Derive Candidate-C1-R1 from Master-R3 with unchanged nine-page main text.
- [ ] Run source lint on both trees and verify old C1 remains a failing regression fixture.
- [ ] Compile, render every page, make contact sheets, and inspect every key-formula page at readable resolution.

### Task 6: Proof audits and terminal

**Files:** five audit records, three reviews, final decision, manifests, ledgers.

- [ ] Run dependency, line-by-line, hostile-falsifier, boundary, and independent-reconstruction passes.
- [ ] Produce upper, lower, and hostile synthesis reviews with exact appendix locators.
- [ ] Apply terminal precedence and record only one controlling terminal.
- [ ] Update claim/theorem/decision ledgers, write `PROJECT_STATE.md` last, and perform read-only verification.

