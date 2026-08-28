# K6 Validation Test Ledger

Validation status: `RED OBSERVED -> GREEN OBSERVED`.

The suite is a falsifier, not theorem evidence. It is required to reject:

1. a deliberately perturbed label-1 reference atom;
2. a deliberately non-normalized raw component;
3. a deliberately perturbed direct-Gram value.

It must also check, at high precision:

- the exact symbolic matching identities;
- legal interior fixtures near `v0=0` and `v0=B0^2`;
- `b=0`, `s=0`, `b<<s`, and `b>>s`;
- `n=1`, `n=16`, and `s^2=n^-1/2`;
- positivity, normalization, reference equality, kernel centering, G1/G2
  agreement, and the certified kernel bounds.

The initial test run must fail because `verify_exact_identities.py` does not
yet exist. After implementation, all tests must pass. Search non-hit remains
diagnostic only.

## Observed cycle

- RED: one discovery error, exactly
  `ModuleNotFoundError: No module named 'verify_exact_identities'`.
- First implementation run: exposed a verifier arity bug and a Decimal
  context/tolerance fixture bug. Root causes were isolated before correction.
- GREEN: `7/7` tests passed; compilation and the standalone 100-digit
  diagnostic also completed with exit code zero.
- The three deliberately corrupted reference, normalization, and Gram
  fixtures were rejected.

No numerical non-hit is used as theorem evidence.

