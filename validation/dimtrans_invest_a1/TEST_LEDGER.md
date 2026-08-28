# DIMTRANS-INVEST-A1 test and execution ledger

## Test-first evidence

Before either implementation existed, the nine-test suite was first run with
eight then-current tests and failed at import with
`ModuleNotFoundError: probe_a` and `ModuleNotFoundError: probe_b`.  Only after
this observed red state were the four scripts created.  An independent
all-line-intersections check was then added for the exact envelope.

Final suite:

1. 35 legal Probe-A count vectors and frozen batch `<=900`;
2. known valid and invalid mass inputs;
3. uniform Probe-A SDP with separate mass/simplex/PSD residuals;
4. Probe-A no-write mode;
5. balanced `h_min` valid/invalid cases;
6. general orbit loss reproduces both K0 active orbits;
7. exact envelope reproduces `263/1824` and its trace normalization;
8. exact envelope agrees with an independent all-pair-intersection evaluator;
9. Probe-B no-write mode.

Final command: Python `unittest discover`, 9 tests, all passed.  The runtime
used NumPy 2.3.5, SciPy 1.16.1, CVXPY 1.7.2, CLARABEL 0.11.1 and SCS 3.2.11.

## Probe A execution

- frozen distinct masses: 485;
- legal counts per mass: 35;
- CLARABEL statuses: 478 `optimal`, 7 `optimal_inaccurate`;
- missing solver solutions: 0;
- records failing a `1e-8` residual gate: 1;
- numerical strict candidates: 0;
- rational reconstruction slots used: 0/2;
- exact counterexample certificates: 0.

No timeout, solver error or inaccurate record was interpreted as
infeasibility.  The complete residual-bearing records are in `probe_a.json`.

## Probe B execution

- exact rational cells: 12,987;
- dimensions/denominators: `d=4`, every `4<=n<=40`;
- each cell: exact balanced-orbit reduction and rational lower-envelope
  intersections;
- promoted formula structures: 1, exact only on frozen `n=16..40` grid;
- optional proportional pairs: not executed because the frozen gate failed;
- floating quantities: readable conversions only.

The scripts support no-write replay.  Search non-hit and finite-grid patterns
are not promoted into continuum theorems.

