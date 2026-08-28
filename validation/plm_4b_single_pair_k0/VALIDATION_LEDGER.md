# K0 validation ledger

Interpreter: bundled Python 3 runtime at the workspace-provided portable path. No solver was used.

## Test-first record

1. Initial system command failed because the Windows `python` app alias was unavailable. Classification: environment failure, no mathematical inference.
2. The same pre-implementation test under bundled Python failed with `ModuleNotFoundError: single_pair_k0`. This is the required red test.
3. After the minimal exact module was added, 6/6 tests passed.
4. A new exact likelihood-distance test was added and failed on missing imports. After the minimal functions were added, 7/7 tests passed.
5. A common-three-point q test was added and failed on missing `raw_q_family`. After implementation, 8/8 tests passed.

Final command:

`<BUNDLED_PYTHON> -m unittest -v test_single_pair_k0.py`

Final result: `8 tests, 0 failures, 0 errors`.

## Exact rational checks

- Seven allocated nonzero characters on the eight-point Walsh group have exact `7 x 7` identity Gram matrix.
- Allocation is `P={1,2}`, `O={3,4}`, `M={5}`, `ab={6,7}` on one support; no frequency repeats.
- Representative common-class inventory with `(p_P,p_O,p_M,p_ab)=(3,5,2,97)` has outcome/propensity sizes `17/15` and passes the `7p_s/5p_t` gates.
- The prohibited mutation that inserts the 97 ab directions into both public classes has sizes `211/209` and fails both count gates.
- Identical eight-point X marginals pass the no-tag gate; replacing only M by a point mass fails it.
- P/O/ab/M representative rational raw laws are strictly positive, normalize exactly, and have exact label-common sign-average references.
- Exact one-observation likelihood energies were computed for both labels. With `N=2,p=1`, every exact finite-mixture chi-square value is strictly below `1/16`.
- The common-three-point q witness at `n=1` normalizes exactly, has positive atoms, uses identical treatment support under both labels, and has exact energy `1/64`.
- Branch tests cover `n=1`, `n=16`, all-zero budgets, budgets below q, and the fully active cell.

## Exact versus heuristic boundary

All listed computations use Python `fractions.Fraction` except the branch predicate's evaluation of `q=1/sqrt(n)`; tested `n` values are perfect squares (`1` and `16`), so the compared q values are exact. No floating result is used as a theorem certificate. The finite checks certify their stated microcosms only; the general class-size, complexity, membership, and testing claims are proved symbolically in the theory files.

## Mutation meaning

- Tag mutation: certifies the validator rejects a component-specific X marginal.
- Complexity mutation: certifies the validator rejects placing the ab off-class dictionary into public classes when its size is unrelated to `s,t`.
- Zero-budget mutation: any two P_X-distinct functions are rejected when the declared corresponding stochastic budget is zero.
