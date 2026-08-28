# PLM-4B-AB-NATIVE-K9 Test Ledger

## Test-first record

The first test suite was written before `verify_exact_identities.py`.  Its
observed RED was the expected import failure.  After the main verifier reached
GREEN, five independent falsifier tests were written before
`falsifier_raw_laws.py`; the second observed RED was again the expected import
failure.  The exact transcripts are preserved in `outputs/RED.txt`.

## Final suite

| Group | Count | Result | What it audits |
|---|---:|---|---|
| main exact verifier | 11 | PASS | channel moments, equal variance, raw laws, common reference, budgets/envelopes, G1/G2 equality, target scale, branch partition |
| independently coded raw-law falsifier | 5 | PASS | raw reconstruction, open-boundary fixtures, corrupted reference, public-class leak, one-observation signature |
| total | 16 | PASS | arithmetic and mutation coverage only |

Both standalone programs returned exit code zero.  Exact fixtures use Python
`Fraction` arithmetic and square-rational variances.  The near-zero and
near-saturation cases are rational points inside the open stratum; they do not
prove a closed-boundary theorem.  The analytic certificates, not test
non-hits, establish the minimax result.

## Preserved outputs

- `outputs/RED.txt`: both test-first failures;
- `outputs/GREEN.txt`: `16/16` final pass summary;
- program stdout may be regenerated read-only from the verifier and falsifier.
