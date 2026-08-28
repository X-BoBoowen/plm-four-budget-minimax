# K10 Test Ledger

## Test-first evidence

`outputs/RED.txt` contains two pre-implementation failures:

1. the 12-test forward suite failed because `verify_exact_identities` did not
   yet exist;
2. the 7-test hostile suite failed because `falsifier_raw_laws` did not yet
   exist.

Both are ordering certificates, not mathematical evidence.

## Final suites

| Suite | Count | Arithmetic/interface | Result |
|---|---:|---|---|
| `tests/test_verify_exact_identities.py` | 12 | exact `Fraction` channel, raw laws, public classes, budgets, G1/G2, target, divergence, all-`n` partition | PASS |
| `tests/test_falsifier_raw_laws.py` | 7 | independent raw reconstruction, boundaries, mutations, full-public-dictionary attack | PASS |

Total: `19/19 PASS`.

## Evidence classification

- **Exact symbolic/certified arithmetic:** rational-square fixtures, raw
  atom identities, moments, Gram energies, target constants and branch logic.
- **Certified analytic proof:** the sixteen files in
  `theory/plm_4b_common_stochastic_k10/`; these carry the theorem.
- **Floating-point estimate:** only a displayed exponential conversion, which
  underflows and is explicitly noncontrolling.
- **Heuristic evidence:** reduced-dictionary attack design only; not proof.
- **Search non-hit:** no mathematical or novelty weight.

Solver failure, timeout, or absence of a discovered witness was never
interpreted as feasibility or theorem validity.
