# R6-P04 Certificate Audit

## Evidence classification

| Item | Class | Scope | Scientific use |
|---|---|---|---|
| B1 crossing/no-crossing formulas | `ANALYTIC` | all strict-domain scalar parameters | correct finite lemma; standard R-F algebra; no positive signal |
| matched static-risk/gradient/Hessian witness | `ANALYTIC` | same scalar domain | refutes static/fixed-feature surrogates only |
| width-two diagonal invariant | `ANALYTIC` | deterministic SGD with identical neurons | exact counterexample to automatic B2 edge composition |
| corrected rational tuple | `EXACT FINITE` | `w0=c=1, eta=1/3, m=n=2` | cross-check only; residuals exactly zero |
| frozen claimed-positive tuple | `EXACT FINITE` | `w0=c=1, eta=1/2, m=n=2` | exact boundary at step one; exposes protocol test error |
| floating-point evidence | none | -- | none |
| heuristic evidence | none | -- | none |
| search/solver non-hit | none | -- | none |
| execution failure | system Python alias unavailable | environment only | zero mathematical evidence; recovered with bundled runtime |

## Exact rational certificate

For `eta=1/3`, `q=2/3`, `w0=c=1`, `m=n=2`:

- `k_*=2`;
- `w_A=-1/9`;
- `w_BA=-1/9`;
- `w_AB=-49/81`;
- B-loss ratio `16/81=q^4`;
- average-risk gap `1040/6561`;
- recurrence, loss-ratio and risk-gap residuals are all exactly zero.

The finite check uses `Fraction`, with no grid, tolerance or completeness claim beyond the specified tuples. The analytic proof controls the general result.

## Freeze integrity

The first five probe files were not edited after D-0127. `FALSIFIER.md` retained its predeclared attacks and received only an execution section. No assumptions were added after observing the symmetry obstruction.

## Signal audit

The result fails two mandatory signal clauses:

1. B1 is automatic from the audited switched-affine reduction.
2. B2 is refuted under the frozen assumptions and would require a new initialization/assignment bridge.

Therefore `positive signal = false` despite correct mathematics.
