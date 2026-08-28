# K4 Validation Ledger

| Test | Arithmetic | Outcome | Proof status |
|---|---|---|---|
| known feasible three-point fixture | exact rational | pass | sanity only |
| moment sum/mean/second/variance | exact rational | pass | sanity only |
| residual envelope in fixture | exact rational | pass | sanity only |
| boundary `p_0` scan | 768 exact rational fixtures | zero feasible nonzero means | diagnostic only |
| boundary saturation implication | analytic | pass | controlling proof |
| Q1 uniform sample-mean risk | analytic | `<=1/sqrt(2n)` | controlling proof |

No floating-point comparison, solver, search non-hit, or timeout is used as mathematical evidence. The executed script is `exact/verify_boundary.py`; its captured output is in `outputs/exact_boundary_diagnostic.txt`.

