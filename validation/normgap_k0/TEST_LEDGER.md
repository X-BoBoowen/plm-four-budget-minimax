# NORMGAP-K0 test ledger

## Scope

The validation script checks only finite projection-state bookkeeping.  It is
not evidence for general complexity, arbitrary precision, or oracle claims.

- Script: `validation/normgap_k0/check_hypercube_dp.py`
- SHA-256:
  `1C116BFD9E3AC689962ECD44C11872CF3662D2C83F33C168C41E936C2EF70195`
- Runtime: bundled Python, standard library only.

## Fresh execution

```text
PASS test_counts_cover_signed_and_zero_weights
PASS test_partition_matches_enumeration
PASS test_conditionals_match_enumeration
PASS test_random_small_instances
PASS total=4
```

## Certificates and limits

1. Count tables are exact Python integers and cover signed and zero weights.
2. One hundred seeded instances with up to eight coordinates match exhaustive
   enumeration exactly at the count level.
3. Partition weights and conditional probabilities are compared in binary
   floating point; these are sanity checks with a `1e-13` tolerance, not exact
   transcendental certificates.
4. The general TV/Wasserstein and precision statements are proved analytically
   in `HYPERCUBE_DP_OR_HARDNESS.md`.

Label: `CERTIFIED FINITE` for integer counts; `HEURISTIC REGRESSION CHECK` for
floating exponential-weight comparisons.

