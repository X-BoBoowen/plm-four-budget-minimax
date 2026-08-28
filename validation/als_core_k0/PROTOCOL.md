# ALS-CORE-K0 CPU validation protocol

**Freeze time:** `2026-08-10T18:42:00+08:00`  
**Status:** `FROZEN BEFORE TESTS / IMPLEMENTATION / RUNS`  
**Purpose:** falsification and proof discovery only; never theorem certification.

## 1. Backend and implementation

- CPU, NumPy/SciPy double precision; no GPU.
- Exact source-equivalent Gauss--Seidel updates from `ALGORITHM_FREEZE.md`.
- Generated true factors may be used to compute MTTKRP via exact Gram/cross-Gram identities, avoiding materialization of `n^3` tensor entries. Tiny instances must compare this path to explicit tensor/unfolding updates.
- `numpy.linalg.solve` is the reference unique solve. No ridge, truncation, restart, or pseudoinverse iterate.
- Exact singular/backend solve failure is recorded `SINGULAR_UPDATE`; nonfinite output is `NONFINITE`.

## 2. Tests before implementation

Write and run tests against a missing implementation so collection/execution fails. Preserve that output. Then implement only enough to pass:

1. `r=1,k=1` exact tensor reaches machine-precision loss after one sequential sweep;
2. duplicated-zero/identical design columns produce a singular Gram and the frozen algorithm raises/records it;
3. factorized MTTKRP update matches an explicitly unfolded tiny tensor update;
4. analytic relative-loss identity matches explicit reconstruction;
5. metric output contains all preregistered residual/conditioning fields;
6. same seed is deterministic and distinct seeds differ;
7. source-default stagnation flag is reported without stopping the frozen fixed-budget run.

No test failure, timeout, or solver failure is mathematical evidence.

## 3. Primary grid

Natural logarithms; duplicate `k` values removed.

```text
r in {2,3,4,6,8,10}
n = r^3
k in {
  r,
  ceil(0.75 r log r),
  ceil(1.00 r log r),
  ceil(1.50 r log r),
  ceil(2.00 r log r)
}
seeds = {0,1,2,3,4,5,6,7}
complete-sweep budget = 30
epsilon_success = 1e-6
```

If a formula produces `k<r`, replace that value by `r`; duplicate configurations are run once. Ground-truth and initialization randomness are both deterministically derived from the run seed using separate NumPy `RandomState` streams.

## 4. Quadratic-source sanity grid

```text
r in {2,3,4,6,8}
n = r^3
k in {r^2-1, r^2}
seeds = {0,1,2,3}
complete-sweep budget = 3
epsilon_success = 1e-8
```

This is a numerical schedule sanity check only. The NeurIPS theorem is for the different parallel algorithm and is not being reproduced.

## 5. Orthogonal proxy grid

```text
r=n in {2,3,4,6,8,10}
T = sum_j e_j tensor e_j tensor e_j
same primary k formulas and seeds
complete-sweep budget = 30
epsilon_success = 1e-8
```

Results are labeled `EXACT ORTHOGONAL PROXY — FLOATING-POINT TRAJECTORY`, not random-tensor transfer.

## 6. Fixed stopping and failure semantics

- Record initialization and every complete sweep through the cap.
- Mark success at the first relative loss `<=epsilon_success`; later sweeps need not run for that trajectory.
- Record the first sweep at which TensorLy's historical default `abs(loss_t-loss_(t-1))<1e-8` would stop; do not stop on it.
- A solve exception/nonfinite value terminates that trajectory with a numerical status, excluded from success/failure rate and reported separately.
- Condition numbers are diagnostics; no condition threshold changes an update.

## 7. Frozen metrics

Per trajectory/sweep:

1. relative Frobenius loss and algebraic loss-squared residual;
2. sweep index and first-success sweep;
3. component score `s_ji = product_m |<u^m_j,f^m_i>|/||f^m_i||`;
4. covered true-component fraction using `max_i s_ji >= 0.5`;
5. occupancy by deterministic `argmax_j s_ji` for each algorithmic column and duplicate excess `sum_j max(count_j-1,0)`;
6. minimum eigenvalue/singular value and condition number for all three Khatri--Rao Grams used in the sweep;
7. diagonal and off-diagonal true pair-overlap energy for `YZ`, `XZ`, and `XY`, with their ratios;
8. factor Frobenius norms and minimum/maximum column norms;
9. source-default stagnation flag;
10. status (`OK`, `SUCCESS`, `SINGULAR_UPDATE`, `NONFINITE`).

Aggregate only predeclared success fraction, median/five-number final loss, median first-success sweep, and numerical-failure count for each `(model,r,n,k)`.

## 8. Interpretation gates

- Favorable success fractions are `HEURISTIC ONLY`.
- Finite failures do not prove Candidate N.
- A clean failure at all tested `r log r` widths is not by itself fatal-gate 9; to call the hypothesis robustly refuted, rule out finite horizon, precision, source-stopping, and small-r effects and supply a structural explanation.
- A sharp orthogonal transition without random-factor agreement triggers the proxy-not-representative risk, not a source result.
- No post-hoc seeds, widths, thresholds, or sweep budgets.

## 9. Raw-output and reproducibility files

- failing-test log;
- passing-test log;
- machine-readable CSV trajectory summaries;
- aggregate CSV/Markdown;
- command/environment README;
- stdout/stderr run log.

## 10. Amendment rule

Immutable. A run-blocking implementation error may be corrected only by a dated append-only amendment stating whether any trajectory result had been observed. Grid/metric/success changes are prohibited.
