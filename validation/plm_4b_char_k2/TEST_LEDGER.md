# PLM-4B-CHAR-K2 Test Ledger

## Pre-run registration

Tests are transcription and falsification aids, never proofs.

| ID | Expected behavior | Bug caught | Pre-run status |
|---|---|---|---|
| A1 | all-zero face gives `X_star=V=0` | spurious boundary term | registered |
| A2 | P1 face gives `X_star=5/64`, `V=1/16` | missing truncated cross term | registered |
| A3 | mirror face gives the same exact pair | illegal orientation substitution | registered |
| A4 | G14 fixture gives `5/1024` versus `1/256` | using untruncated `a t` | registered |
| A5 | rational grid returns exact positive Fraction ratios | float-based false certificate | registered |
| O1 | outcome-approx masses normalize, stay nonnegative, and share `E[TY]=Delta` | invalid PLM law or observational mismatch | registered |
| O2 | outcome-approx alternative kernel is exactly `gamma^2` | lost cancellation | registered |
| P1 | propensity-approx masses normalize, share `E[TY]=Delta`, and retain variance | invalid mirror construction | registered |
| P2 | propensity-approx kernels equal their rational closed forms | illicit O/P symmetry substitution | registered |
| OP3 | full `4p^2` component enumeration equals the tensorized formula | diagonal-count or Gram error | registered |

The initial algebra test run must fail because `algebra_falsifier` does not
exist. Only after that failure may the minimal exact implementation be added.

The initial orientation test run must likewise fail because
`exact_orientation_check` does not exist. The checker is added only after that
failure is observed. Exact agreement is a transcription certificate, not a
proof of the minimax theorem.

## Execution record

- Algebra pre-implementation failure: observed as registered.
- Orientation pre-implementation failure: observed
  `ModuleNotFoundError: exact_orientation_check`.
- Final combined run: `10/10` tests passed.
- Arithmetic type: exact `fractions.Fraction`; no float tolerance appears in
  an acceptance condition.
- Full exact fixture values are recorded in
  `outputs/ORIENTATION_EXACT_REPORT.md`.
