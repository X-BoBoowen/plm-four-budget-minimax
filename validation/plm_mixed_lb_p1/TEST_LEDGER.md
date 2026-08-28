# PLM-MIXED-LB-P1 Exact-Checker Ledger

## Classification

- Arithmetic: exact `fractions.Fraction` except the separately labelled float-consistency comparison.
- Scope: finite transcription checks only.
- Prohibited inference: passing tests, a search non-hit, timeout, or program failure is not a mathematical proof or counterexample.

## TDD record

1. `test_exact_mixture_check.py` was created before `exact_mixture_check.py`.
2. The first run exited with status `1` and the expected `ModuleNotFoundError: No module named 'exact_mixture_check'`.
3. The minimal checker was then implemented.
4. The green run exited with status `0`: `Ran 11 tests ... OK`.

## Registered checks

| Check | Arithmetic | Failure caught | Result |
|---|---|---|---|
| nonzero-`Delta` channel kernel | rational exact | missing cross term or denominator | pass |
| alternative `K_1=gamma^2` | rational exact | failed exact simplification | pass |
| `p=1,N=2` closed form | rational exact | missing `-1` normalization | pass |
| same coordinate/equal sign | rational exact raw mass sum | wrong sign-pair count | pass |
| same coordinate/opposite sign | rational exact raw mass sum | sign erasure | pass |
| different coordinates | rational exact raw mass sum | spurious Walsh cross term | pass |
| complete `4p^2`, `p=2,N=2` | rational exact | mixture-weight normalization | pass |
| odd `N`, `p=3` | rational exact | accidental even-`N` assumption | pass |
| `rho=1/4` alternative boundary | rational exact | frozen-parameter transcription | pass |
| rational-versus-float | exact plus labelled float | numeric conversion error | pass |
| `|Delta|=1` rejection | exact validation | zero reference denominator | pass |

## Independent expected fixtures

- `K(1/8,1/4,1/6,1/32)=19/341`.
- With `K=1/4`, `N=2,p=1`, chi-square is `1/16`.
- With `K=1/4`, `N=2,p=2`, chi-square is `1/32`.
- With `K=1/4`, `N=3,p=3`, chi-square is `1/16`.
- At the alternative frozen boundary, the expected kernel is `gamma^2`.

These fixtures were hand-derived and are not computed by the checker function under test.
