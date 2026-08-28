# Exact/Symbolic Test Record

Role: finite arithmetic falsifier and regression support; not a replacement for the analytic certificates.

## Test-first record

1. The test file was written before `crad_symbolic.py` existed.
2. The first standard-library test run failed with `ModuleNotFoundError: No module named 'crad_symbolic'`, confirming that the tests were not vacuously exercising an older implementation.
3. The minimal exact-arithmetic implementation was then added.
4. A second test expansion was written before the new identity/entropy helpers; its first run failed because `entropy_certificate` was absent.
5. The helpers were added and the full suite rerun.

## Final command and result

`<BUNDLED_PYTHON> -m unittest -v test_crad_symbolic.py`

Result: `9 tests`, `OK`, elapsed `0.001s`.

## Covered exact checks

- known-feasible `c_rad` values, including `1/10000`;
- known-infeasible unscaled construction at `c_rad=1/100`;
- rejection of negative and zero `c_rad` and acceptance of arbitrarily tiny positive values;
- exact `lambda=min{1,192c/23}` and its positive first/second powers;
- P/O/M normalized coefficient inequalities;
- exact P and O/M common-reference identities using rational arithmetic;
- exact lower target coefficients and the M-versus-O extra `lambda` loss;
- exact three-point mass normalization, mean, second moment, variance, and positivity for rational channel parameters;
- `n=1`, `n<16`, `n=16` equality, zero-budget, and small-budget splice routing via the exact test `n*budget^4>=1`;
- `p=ceil(exp(0))=1` at zero budget;
- the nonparametric ceiling/log certificate premise `N budget^2>=8`;
- `a=t`, `b=s`, and `s=t` equality faces;
- a rational-versus-float consistency check used only as an auxiliary diagnostic.

No floating result is used to certify a universal inequality. No search non-hit is interpreted as feasibility.

