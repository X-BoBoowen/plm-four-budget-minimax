# PLM-4B correction integration R0 implementation plan

**Goal:** Integrate only frozen C01--C12/ATTR corrections into a new Master-R4, freeze it, derive Candidate-C2, and close all source/build/visual/equivalence gates without touching protected inputs.

**Success criteria:** protected manifest re-matches; 11 adversarial mutations are detected; revised source passes all registered semantic checks; the rebuilt obligation matrix has `OPEN=0`, `KILLED=0`, and valid locators; Master-R4 builds cleanly and passes every-page visual review; its scientific source is frozen before Candidate creation; Candidate-C2 builds in anonymous ICLR 2027 review mode with at most nine numbered main pages; normalized scientific source is equivalent; three internal AI audits pass.

## Task 1: test harness first

- Add unit tests for the integration validator before adding its implementation.
- Cover old `c_rad=0`, unscaled P/O/M, zero-radius quotient, old `d_rho=4`, missing joint class, old B.12, old B.14, false amplification prose, missing Hellinger square root, absent sample space, and fixed-Gamma misreading.
- Run the tests and record the expected missing-implementation failure.
- Implement the smallest validator that parses registered source obligations and controlled mutations; rerun unit tests.

## Task 2: Master-R4 derivation and C01--C04

- Mechanically copy the protected Master-R3 source/build support into `paper/master_r4/`, adding the already-present protected Candidate figure generator/data needed to make the reproducibility statement true.
- Patch theorem domain, positive-radius complexity, model/quantifier definitions, K0 P/O/M scaling, K1 scalar cap, constants, and all-n splice propagation.
- Run the focused validator after each correction group.

## Task 3: C05--C09 upper/boundary import

- Replace the unsupported joint-fit transfer with the K2 countable joint-class localization and full basic-inequality chain.
- Replace the O all-z chain, five-term source map, explanatory prose, and tail integration.
- Import the independent R replay and corrected source map.
- Correct the Bhattacharyya coefficient/squared coefficient distinction.
- Run semantic and mutation checks.

## Task 4: C10--C12 and attribution propagation

- Define the measurable sample space, M1/Q1 decision order and n/budget-dependent admissible public pairs.
- State the statistical (not automatically causal) target boundary.
- Correct Gu/TAME/ab/M/O/P attribution and nonclaims in every affected main-text, table, caption, ledger, and index location.
- Verify the canonical bibliography remains byte-identical.

## Task 5: obligation matrix and internal audits

- Rebuild all 66 inherited obligations with new locators and add C01--C12 obligations.
- Validate locator existence, source type, dependency, counterexample, and reviewer-closure fields.
- Produce proof-import, theorem/claim-consistency, and hostile Reviewer-2 audits, explicitly retaining zero human-audit credit.

## Task 6: Master build, render, inspect, freeze

- Build from clean auxiliaries; reject any error, undefined cite/ref, duplicate label, overfull, or underfull box.
- Render every page to PNG, inspect all pages, and record page/PDF hashes.
- Freeze a deterministic scientific-source manifest and bundle hash.  No scientific source changes after this point.

## Task 7: Candidate-C2 derivation and verification

- Derive Candidate-C2 only from frozen Master-R4.
- Build under the official anonymous ICLR 2027 template; verify nine-page main-text boundary, bibliography/appendix order, metadata, paths, figure source, AI-use, and reproducibility statements.
- Render and inspect every page.
- Compare scientific manifests and ordered section/theorem/equation/label/citation digests.

## Task 8: closeout

- Re-run unit, mutation, semantic, build, PDF, metadata, equivalence, locator, and protected-input checks.
- Write the final manifest/audits and append the R0 result to `DECISION_LOG.md`.
- Update `PROJECT_STATE.md` last; after that perform read-only verification only.

