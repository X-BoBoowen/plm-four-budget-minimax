# DIMSEL-K0 validation and search specification

## Purpose

The code has two sharply separated roles:

1. exactly replay proposed rational certificates and counterexamples;
2. heuristically attack `H_=` by proposing active sets or strict witnesses.

No finite search, grid, timeout or solver status proves continuum CD4.

## Frozen objects

- all 20 nonnegative four-category count vectors summing to three;
- the four preregistered lower families;
- interior, one-small-mass, equal/two-level and fully asymmetric masses;
- `3p_i` and `6p_i` crossings;
- rank-one, rank-two, full-rank, regular, needle/sliver and anisotropic Grams;
- floating primal/dual residuals and exact rational replay.

## Exact routines

`dimsel_k0.py` uses `fractions.Fraction` for count losses, categorical
covariance, moment residuals, determinants/principal minors, chart weights and
lower witnesses.  A promoted strict counterexample must have a positive exact
`strict_slack`; floating candidates are inadmissible until rationalized.

The three chart formulas are continuum claims only because their symbolic
case conditions and moment identities are proved in
`FOUR_CATEGORY_CERTIFICATE.md`.  The denominator-36 rational grid is a test
of implementation consistency, not a finite reduction of the simplex.

## Floating routines

For interior `p`, `solve_dual_sdp` minimizes the normalized top eigenvalue.
It reports solver name/status, dual PSD residual, alpha-sum residual and
minimum alpha.  Near singular faces, a fallback solver may return inaccurate
values; these records are never interpreted as mathematical infeasibility.

The extended falsifier uses seed `20260813` and 320 random additions to the
fixed structured masses.  Its non-hit field is hard-coded false as a theorem
claim.

## Reproducible commands

From the project root, with NumPy, CVXPY and pytest available:

```powershell
$env:PYTHONPATH=(Resolve-Path 'validation/dimsel_k0').Path
python -m pytest validation/dimsel_k0/test_dimsel_k0.py -q
python validation/dimsel_k0/run_exact_audit.py
python validation/dimsel_k0/run_falsifier.py --samples 320 --seed 20260813
```

The test environment used in this round was isolated outside the project
tree.  It is not a project dependency or scientific artifact.

