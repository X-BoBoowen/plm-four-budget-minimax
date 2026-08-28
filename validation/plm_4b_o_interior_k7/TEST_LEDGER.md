# K7 Validation Test Ledger

Status: `RED OBSERVED -> GREEN OBSERVED`.

## Test-first contract

The production verifier did not exist when the test suite was first run with
the bundled Python. Discovery failed with the expected
`ModuleNotFoundError`. Only then was the minimal verifier implemented.

The nine tests cover:

1. exact cross-multiplied identities and an exact `Fraction` fixture;
2. 120-digit fixtures near `v0=0` and `v0=B0^2`;
3. `a=0`, `t=0`, `a<<t`, `a>>t`, `n=1`, `n=16`, and exact `Nt^2=8`;
4. treatment moments, raw positivity/normalization, atomwise common reference, and observable `TY` matching;
5. centered G1 coefficients, exact label-1 cancellation, G1/G2 same/opposite-sign blocks, and closed-form `K1`;
6. explicit kernel, separation, all-radii, and log-dictionary bounds;
7. rejection of invalid frozen domains;
8. rejection of corrupted common-reference, raw-normalization, direct-Gram, and hidden label-1-term fixtures.

The exponentially large Walsh dictionary is never materialized. Exact
identities support the analytic derivation; high-precision non-hits are only
falsifier evidence.

## Observed cycle

- Correct RED: one import error because `verify_exact_identities.py` was absent.
- GREEN: `9/9` unit tests passed.
- Compile: verifier and tests compiled with exit code zero.
- Standalone diagnostics: exact symbolic/Fraction checks and six 120-digit fixtures completed with exit code zero.

