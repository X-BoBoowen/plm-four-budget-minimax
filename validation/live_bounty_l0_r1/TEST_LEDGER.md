# LIVE-BOUNTY-L0-R1 test ledger

Status: `4/4 PASS — COMBINATORICS ONLY`.

The original four tests cover only:

1. exact product-class cardinality in small cases;
2. brute-force VC dimension in small cases;
3. the forbidden trace for two ordered points in one block;
4. shattering one point per block.

These tests validate cardinality/VC combinatorics only.  **They do not validate
differential privacy, adjacency conversion, an all-length mechanism, or PAC
accuracy.**

## Fresh execution

- Initial launcher attempt: the system `python` application alias was absent;
  exit code 9009.  This was an environment-launch failure and did not execute a
  test.
- Controlled rerun: workspace-bundled Python 3, `unittest discover`, the
  original unmodified test directory.
- Result: **4/4 passed**; test-reported runtime `0.015 s` (wall-clock
  `0.112285 s`).
- Pre-terminal verification rerun with bytecode writes disabled: **4/4
  passed**, test-reported runtime `0.014 s`.
- Tests passed: exact cardinality, exact small-case VC dimension, forbidden
  two-point trace, and one-point-per-block shattering.

No DP test was added because numerical or enumerative tests cannot certify the
required output-law inequalities.
