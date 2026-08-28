# Test ledger

## Intake verification

| Suite | Fresh result | Status |
|---|---:|---|
| CURRICULUM-D0 | 17/17 | PASS |
| SYMCURR-K0 | 21/21 | PASS |

## K1 test-first record

- Initial RED: 16 tests failed because the required K1 modules were absent.
- Geometry/certificate/native implementation: the same 16 tests passed.
- Quotient rescoring RED: required quotient helpers absent; GREEN after the
  exact/heuristic record implementations.
- Rational interval RED: interval module absent; GREEN after rational
  Krawczyk and Schur implementation.
- Transverse interval RED: transverse propagation absent; GREEN after
  implementation.

## Final fresh execution

| Suite | Result | Runtime |
|---|---:|---:|
| CURRICULUM-D0 F1 | 6/6 | 0.005 s |
| CURRICULUM-D0 F2 | 5/5 | 0.004 s |
| CURRICULUM-D0 F3 | 6/6 | 0.005 s |
| SYMCURR-K0 | 21/21 | 0.078 s |
| SYMCURR-K1 | 25/25 | 1.348 s |

All 63 tests passed.  Test coverage includes exact
one-step invariance and ratio preservation, contribution proportionality,
normalization redundancy, manifold dimension, tangent unit direction, quotient
construction, Jordan-chain detection, frozen candidate grammar, cyclic versus
noncyclic controls through the inherited K0 suite, strict/equality gates,
interval residual and Schur contracts, open-box volume, permutation-invariant
specialization, matched fixed-gate equality, and native/control risk equality.
