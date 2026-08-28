# ALS-CORE-K0 algorithm freeze

**Freeze time:** `2026-08-10T18:40:01.9624091+08:00`  
**Status:** `FROZEN AFTER PROTOCOL / MODEL AND BEFORE TARGET / DERIVATION / SIMULATION`  
**Chosen variant:** TensorLy 0.9.0 standard sequential CP-ALS update map, random initialization, no normalization or regularization.

## 1. Why this is the chosen source variant

The NeurIPS 2025 theorem analyzes a non-standard parallel/Jacobi update, while its supplement evaluates standard sequential ALS through TensorLy 0.9.0 `parafac`. The K0 question is specifically whether multiple sequential sweeps evade the one-shot `r^2` pair-span proof. Therefore this file freezes the exact public sequential update code path, not Algorithm 1's parallel theorem map.

No result for this frozen algorithm may be described as covered by the NeurIPS theorem.

## 2. Public executable call

For a run budget `T_max` and integer seed `s`, the mathematical/code reference is:

```python
tensorly.decomposition.parafac(
    T,
    rank=k,
    n_iter_max=T_max,
    init="random",
    normalize_factors=False,
    orthogonalise=False,
    tol=0,
    random_state=s,
    l2_reg=0,
    mask=None,
    sparsity=None,
    fixed_modes=None,
    linesearch=False,
)
```

`tol=0` disables TensorLy's change-in-error early exit so the theorem's fixed sweep horizon is observable. This changes no ALS iterate before the source experiment's default stagnation rule would fire. The validation separately reports when the source default `abs(error[t]-error[t-1])<10^-8` would have stopped. This stopping-only choice is frozen now and cannot be altered after results.

## 3. Initialization

TensorLy 0.9.0 `init='random'` calls `random_cp(..., normalise_factors=False)` and draws all entries of

```text
X^0 in R^{n x k}, Y^0 in R^{n x k}, Z^0 in R^{n x k}
```

independently from `Uniform[0,1)`, using NumPy `RandomState(seed)`. CP weights are the all-ones vector. There is no Gaussian initialization, centering, variance normalization, SVD initialization, or component rebalancing.

## 4. Exact Gauss--Seidel sweep

Let `T_(m)` be the mode-`m` unfolding under TensorLy's convention and `odot` the matching columnwise Khatri--Rao product. One complete sweep updates modes in order `X,Y,Z`:

```text
G_X^t = (Z^t)^T Z^t hadamard (Y^t)^T Y^t
M_X^t = T_(1) (Z^t odot Y^t)
X^(t+1) G_X^t = M_X^t

G_Y^t = (Z^t)^T Z^t hadamard (X^(t+1))^T X^(t+1)
M_Y^t = T_(2) (Z^t odot X^(t+1))
Y^(t+1) G_Y^t = M_Y^t

G_Z^t = (Y^(t+1))^T Y^(t+1) hadamard (X^(t+1))^T X^(t+1)
M_Z^t = T_(3) (Y^(t+1) odot X^(t+1))
Z^(t+1) G_Z^t = M_Z^t.
```

Because the Grams are real symmetric, TensorLy's transposed `solve` is algebraically the unique right solve above. New `X` is immediately used in the `Y` update; new `X,Y` are immediately used in the `Z` update.

## 5. Inverse, tie breaking, and singular updates

- If `G_m` is nonsingular, the update is the unique least-squares minimizer `M_m G_m^{-1}`.
- This variant does **not** use the Moore--Penrose pseudoinverse and does not choose a minimum-norm solution at singularity.
- If an exact or backend-detected singular solve occurs, the public algorithm raises a linear-algebra error. K0 records `SINGULAR_UPDATE`; it does not regularize, truncate, resample, or switch to a pseudoinverse.
- Consequently a valid positive theorem must prove the relevant Grams nonsingular along the path with the claimed probability.
- A diagnostic pseudoinverse may be computed after failure only in a separately labeled audit and cannot count as an iterate of the frozen algorithm.

## 6. Normalization and scaling

`normalize_factors=False`; weights remain one; no per-column or per-matrix normalization occurs. CP scaling symmetry is therefore unconstrained. Factor norms, maximum column norms, and Gram condition numbers must be monitored. A scaling blow-up with low/flat objective is a legitimate numerical/dynamical observation, not automatically success or failure.

## 7. No hidden modifications

There is no resampling, truncation, ridge term, damping, line search, orthogonalization, deflation, column pruning, restarts, winner-take-all step, or access to the true factors. The validator may exploit the known generated factors only to compute the mathematically identical MTTKRP efficiently and to report diagnostics.

## 8. Iterations, stopping, and output

- One iteration means one complete `X,Y,Z` Gauss--Seidel sweep.
- The run checks relative Frobenius loss after initialization and after every complete sweep.
- It may return early only when relative loss is at most the frozen target `epsilon`.
- Otherwise it runs exactly `T_max` sweeps unless a solve fails or nonfinite arithmetic occurs.
- The output is the last complete factor triple. Partial-sweep objectives are diagnostics only.

The public source experiment used the default error-change tolerance `10^-8` and fixed caps 100 (`n=500`) or 20 (`n=1000`). Those are historical experimental settings, not theoretical guarantees. K0's fixed-budget use of the same iterate map avoids equating stagnation with target accuracy.

## 9. Probability and output goal

Randomness is the frozen tensor draw plus the independent TensorLy uniform initialization/seed. Success is tensor-objective accuracy only. Individual component recovery, permutation matching, or balanced factors are not required.

## 10. Amendment rule

Immutable. Any implementation discrepancy is fatal unless corrected by an append-only amendment that identifies the observed discrepancy and whether any run result was already seen. No amendment may introduce a new update rule.
