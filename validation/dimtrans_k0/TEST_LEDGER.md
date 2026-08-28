# DIMTRANS-K0 test and execution ledger

## Red-before-green record

1. `test_exact_family.py` was created before `exact_family.py`; the first run
   failed with `ModuleNotFoundError`.
2. The initial orbit implementation exposed two incorrect expected values in
   the test (`B` norm and `B` mass eigenvalue); the independently recomputed
   rational values replaced those test typos before proceeding.
3. Candidate tests were added before `candidate_parameters`; import failed.
4. The `n=5` lowest-degree lock test failed against the unpromoted
   square-deficiency sketch (`7/90 != 29/375`), forcing the selection audit
   before the sole formula was formally promoted.
5. `test_independent_replay.py` was created before its module and failed with
   `ModuleNotFoundError`.
6. The rational/float diagnostic test was added before its function and
   failed with `ImportError`.
7. The no-write runner-mode test was added before `output_enabled` and failed
   with `ImportError`.

## Final test suite

Fifteen tests pass.  They cover:

- mass eigenvalues and direct mode projections;
- `(s,h)` reduction and the `h=s` minimum;
- A0 primal/dual exact replay;
- unique formula lock at `n=5`;
- exact discovery range `4..64`;
- exact frozen falsifier range `4..256`;
- invalid `n=3` boundary;
- independent coordinate-level replay;
- zero trace/primal residuals;
- readable `n=5,6` instances;
- rational-versus-floating diagnostic agreement.
- final no-write execution mode.

Command:

```text
python -m unittest discover -s validation/dimtrans_k0/tests -v
Ran 15 tests in 0.316s — OK
```

## Falsifier execution

`run_falsifier.py` wrote 253 exact records to
`output/exact_falsifier.json`.  Every record has:

- `all_constraints=true`;
- agreement between reduced and independent coordinate implementations;
- exact zero trace and primal residuals;
- exact minimum dual residual zero;
- active orbits `[1,2]`;
- positive exact benchmark gap.

Floating fields in the JSON are labeled diagnostics and were not used to
decide any sign.

The final full replay was also run with `DIMTRANS_NO_WRITE=1`; it reported
`passed=True records=253 no_write=true` and did not alter the evidence file.
