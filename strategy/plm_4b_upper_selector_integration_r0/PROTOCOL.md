# PLM-4B Upper Selector Integration R0 Protocol

## Freeze

- Phase: `PLM-4B-UPPER-SELECTOR-INTEGRATION-R0 — MASTER-R9 / CANDIDATE-C7`
- Frozen at: `2026-08-27T17:09:21.1409476+08:00`
- Observation state: K1 authority and both protected parent trees were read and hashed; no R9/C7 manuscript tree existed and no manuscript edit had occurred.
- Status: `FROZEN BEFORE DERIVATION OR MANUSCRIPT EDIT`

This protocol implements the PI authorization accepting and closing
`PLM-4B-UPPER-SELECTOR-VALIDATION-K1 TERMINAL A`.  It does not authorize a
theorem-field change, external review, blind packaging, H2 access, submission,
upload, or public release.

## Controlling inputs

| Artifact | SHA-256 |
|---|---|
| K1 `FINAL_DECISION.md` | `7CBC38D94FAEBF4AF8A4140BC610BD791D5ED5CC17E63CC816A54DD17D6286DE` |
| K1 `INTEGRATION_SPEC.md` | `1C7D9988E2B1044AA6DDCEE41C11BDFDE301F2E096F0057B6D4A812F2689E011` |
| K1 `CONSTANT_DEPENDENCY_DAG.md` | `22D5FF2FA23DE700D25E0890FD397EA8D665C2C1DF6F58836EC818B78DD16895` |
| K1 `EMPIRICAL_NORM_REPAIR.md` | `316D31D9CECB4246C1705851C56EE2635FCB78A90CA79D2F80411F07C6BAAB4C` |
| K1 `SELECTOR_AND_FALLBACK_PROOF.md` | `8954E6D628EC8DCC91F1FB9ED047E3B01CCD703B88AF28B9AA049EF4DFBA10A3` |
| K1 `FULL_REPLAY_AUDIT.md` | `7569EF2825E67B9759F302C768155AE682A73A9C8D6EB29D96F646DD63C51AAE` |
| K1 `FALSIFIER.md` | `2F7CD02D0887A1E00EF93CACE523B787B654BB45393FA95BD8334B0CF9AB5686` |
| K1 Reviewer-2 | `EAA8AA46FBCEE72448E5E91068AEED65C360F40353476C6851AD9E86FA4F5A51` |
| Candidate-C6-R1 PDF | `F014C7046C22C57B60D625C11407DD8A6CA363C001B64D314F6164F3B86C7654` |
| Master-R8-R1 PDF | `5C2418B3308DACB160CA872199724AEB7CEF4E7CAF16A1FF4C7A28C0B1B586AD` |
| Candidate-C6-R1 Appendix B | `4E01DBE8CC7F5850BB7624FC8CF120177C71E825BBE1CECBF29C0380BAE47145` |
| Master-R8-R1 Appendix B | `4E01DBE8CC7F5850BB7624FC8CF120177C71E825BBE1CECBF29C0380BAE47145` |
| canonical `literature/references.bib` | `B2E428B79BC5E8C6F2984BFE747E7583DE0DDAA787A3C3C7B865097DF8CC0B37` |

Protected tree digests at freeze are
`5FCAD4A4BC76A21A70581DFA315CAFEF4BD90E1D7CD3292456C941295281D774`
for Candidate-C6-R1 and
`3F6E394632340D3E63E777F64F916151E36571778218FB8EC8BAA7356B1B9190`
for Master-R8-R1.  The digest is SHA-256 of the sorted lines
`relative-path<TAB>file-SHA-256<TAB>byte-count`.

## Execution order

1. Freeze this protocol, `AUTHORIZED_DIFF.md`, `PI_CORRECTIONS.md`,
   `TEST_RULES.md`, and `TERMINAL_RULES.md`; record their hashes.
2. Write validation gates against the desired R9/C7 state and run them on
   C6-R1 to observe the intended failures.
3. Copy each protected parent tree to its new derivative directory without
   altering the parents.
4. Edit only `appendices/B_upper_proof.tex` in each derivative, importing I1--I9
   subject to PI-C1--PI-C5.
5. Require the two derivative Appendix B files to be byte-identical.
6. Run source-diff, constant-DAG, empirical-norm, selector, fallback, Q1,
   mutation, exact/symbolic, and protected-artifact checks.
7. Build both derivatives, inspect logs, render every PDF page, and compare
   page raster hashes.
8. Write the proof-import, DAG, build/visual, manifest, red-team, and final
   decision records.
9. Append `DECISION_LOG.md`, then write `PROJECT_STATE.md` last.
10. Perform only read-only verification after `PROJECT_STATE.md`.

## Scientific invariants

- Theorem 1, Propositions 2--3, Q1/M1 quantifiers, fixed infinite
  standard-Borel space, assumptions, learner information, lower bounds, title,
  abstract, introduction, positioning, bibliography, figures, citations, and
  the nine-page main text are immutable.
- The only authorized scientific-source path is
  `appendices/B_upper_proof.tex` in the two new derivative trees.
- The two derivative scientific source trees must be byte-identical.
- Comparator slacks are proof-only and are removed by scalar tail-event
  continuity.  They never enter the estimator.
- Estimator tuning is fixed upstream and cannot be enlarged downstream.
- Raw and clipped estimators remain distinct until projection
  nonexpansiveness is invoked.

## Amendment rule

Frozen gates may not be weakened or overwritten.  A necessary correction must
be appended as a dated amendment that states its reason, whether any derivative
or test result had been observed, and whether the correction changes the
theorem field.  A theorem-field change forces Terminal C.

