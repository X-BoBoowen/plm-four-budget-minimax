# PLM-MIXED-LB-K0 Test Ledger

## Pre-run registration

These tests were written before running any symbolic checker. They validate only the frozen grammar and do not search over constructions.

| ID | Type | Expected result before run | Mathematical purpose | Initial status |
|---|---|---|---|---|
| T1 | known feasible | exact binary joint-mass expansion | verifies PLM density algebra | `PASS` |
| T2 | exact rational enumeration | exact `K(b,b')` identity | checks all four `(t,y)` cells | `PASS` |
| T3 | exact rational enumeration | `K_1=gamma^2` | checks alternative cancellation | `PASS` |
| T4 | exact finite enumeration | mixture chi-square formula | checks diagonal/off-diagonal and signs | `PASS` |
| T5 | known infeasible | `p=1` divergence grows | prevents single-component false signal | `PASS` |
| T6 | known infeasible | unscaled `gamma=rho` fails the registered complexity constant | tests the critical-radius bottleneck | `PASS` |
| T7 | known feasible | `gamma=rho/64` passes the same constant | validates frozen scaling | `PASS` |
| T8 | boundary | probabilities valid and `v>=1/3` at `rho=1/4` | bounded PLM check | `PASS` |
| T9 | rational-versus-float | exact fraction and float evaluations agree | detects numerical transcription error | `PASS` |
| T10 | known infeasible | unmatched `TY` channel leaves exact `Delta` discrepancy | validates compensation necessity | `PASS` |

## Evidence labels

- T1--T4 and T10 are intended as exact symbolic identities.
- T5--T8 are deterministic inequality checks.
- T9 is only a consistency check; the proof uses the rational inequality, not floating point.
- A test failure is evidence of a transcription or construction problem, never evidence that the theorem is impossible without analytic diagnosis.

## Run record

Initial framework command: the bundled Python reported `No module named pytest`; inspection also found no `sympy`, and the system had no second Python. This was classified as an environment/dependency failure before any mathematical test executed.

Minimal dependency-free rerun:

```text
python validation/plm_mixed_lb_k0/tests/test_frozen_mixture.py
```

Result: `10/10 passed`, exit code `0`. The rerun used only Python's standard-library `fractions` and exact finite enumeration. No Monte Carlo, optimizer, search, or floating-point non-hit supports the theorem. The general identities remain established analytically in `MIXTURE_DIVERGENCE.md`; the script is a transcription regression check.
