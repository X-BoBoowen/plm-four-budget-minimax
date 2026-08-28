# JDP-ADV-LB-K0 Test Ledger

Status: `SANITY CHECKS COMPLETE — NO LP OR SOLVER USED`

## 1. Exact symbolic tests

| ID | Test | Expected | Result | Label |
|---|---|---|---|---|
| T1 | enumerate `{-1,+1}^b`, `b=1,...,6`, and sum integer outer products | diagonal `2^b`, off-diagonal zero | pass for every `b` | exact integer sanity check |
| T2 | `d=8,b=2,T=256` divisibility | `q=T/2^(b+1)=32` integer | pass | exact integer sanity check |
| T3 | `d=8,T=256,epsilon=1` regime | `T>=d^(5/2)` | pass (`256>=181.019...`) | regime check; decimal shown only for convenience |
| T4 | reward symmetrization | for both signs, `E[sigma Y]=mu` | pass by two-case algebra | exact symbolic |
| T5 | sparse record map | exploration loss coordinates in `{0,1}`; exploitation input zero | pass | exact symbolic |
| T6 | one-record replacement | at most one PSD loss vector changes | pass | exact causal audit |
| T7 | block-one replacement | block-two input/output law unchanged after reset | pass | exact causal audit |
| T8 | true expert loss conversion | expected excess equals pseudo-regret divided by two | pass | exact symbolic |

The small cube enumerations confirm but do not replace the all-`b` proof in
`FINITE_FAMILY.md`.

## 2. Little-o diagnostics

For `d=8,16,32,64,128`, a floating diagnostic evaluated the three normalized
forms after removing universal constants. The exploration and leading PSD
ratios equal `d^(-1/8)`; the privacy ratio decays as a polynomial times
`2^(-d/6)`. The numerical values trend downward as predicted.

Label: `FLOATING-POINT HEURISTIC ONLY`. The terminal does not use these
numbers; it uses the exact asymptotic limits in `PHASE_PRIVATE_FALSIFIER.md`.

## 3. Optional LP disposition

No LP was run. It has no decision value after an asymptotic exact-family
falsifier. Therefore no `tests/` or `outputs/` directory and no floating or
rational certificate were created. Solver non-use is not evidence; the
analytic upper certificate is the evidence.

## 4. Failure semantics

No program failure, timeout, or solver status was interpreted as mathematics.
The naive one-release prefix route was rejected by an explicit rank-deficient
ordering, not by a failed search.

