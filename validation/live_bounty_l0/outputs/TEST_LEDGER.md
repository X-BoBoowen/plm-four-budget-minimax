# LIVE-BOUNTY-L0 validation test ledger

## Test-first record

- RED: four tests failed because `threshold_products.py` did not exist.
- GREEN: after the minimal exact combinatorial implementation, the same four
  tests passed.

## Fresh bounded-probe run

| Suite | Result | Runtime |
|---|---:|---:|
| LB2 product-threshold finite checks | 4/4 | 0.015 s |

Coverage:

1. exact class cardinality;
2. exact brute-force VC dimension for all `k<=3,N<=3`;
3. forbidden `(1,0)` trace for two ordered points in one block;
4. all `2^k` traces on one point per block.

Evidence level: `CERTIFIED FINITE`. The proof in
`theory/live_bounty_l0/PRIMARY_PROOF.md` is the controlling general evidence.

