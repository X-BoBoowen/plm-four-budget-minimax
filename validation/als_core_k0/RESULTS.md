# ALS-CORE-K0 CPU validation results

**Evidence class:** double-precision floating-point trajectories.  
**Theorem status:** none.  
**Protocol changes:** none.

## Execution integrity

- The prescribed test suite first failed because `als_core` did not exist; the failure log is preserved.
- After the minimal implementation, all 7 tests passed, including explicit-unfolding equivalence and singular-no-fallback behavior.
- Exactly 456 preregistered trajectories ran: 208 primary random, 208 orthogonal proxy, and 40 quadratic sanity.
- Numerical solve/nonfinite failures: `0`.
- No additional widths, seeds, sweeps, thresholds, or reruns were added.

## Aggregate outcomes

| Suite | Successes / runs | Interpretation |
|---|---:|---|
| primary random | `57 / 208` | finite-horizon mixed behavior; not a convergence probability estimate for asymptotics |
| orthogonal proxy | `61 / 208` | close qualitative match to primary grid; no transfer theorem |
| quadratic sanity | `19 / 40` | all `k=r^2-1` runs miss `1e-8` by three sweeps; `19/20` `k=r^2` runs hit it by three sweeps |

The lone `k=r^2` non-hit had no solver failure and does not contradict a high-probability/asymptotic statement.

## Main observations

1. At `k=r`, losses frequently stabilized near `sqrt(m/r)` for small integers `m`, aligned with missing-component coverage. This is consistent with subset/swamp behavior.
2. Near `k=r log r`, median loss often fell rapidly at first and then slowly. For `r=10`, no tested width succeeded by 30 sweeps, but median loss at `k=18` reached `9.29e-4` and remained decreasing.
3. More width was not monotonically faster. At `r=10`, median sweep-30 loss was lower at `k=18` than at `k=24,35,47`.
4. Coverage alone was not sufficient: some configurations had full diagnostic coverage well before the objective became small.
5. Larger widths retained more off-diagonal pair energy and had pair-Gram condition numbers in the hundreds/thousands, without solve failure.
6. Orthogonal and random-factor trajectories were qualitatively similar on this finite grid; this supports using the proxy for diagnosis but does not certify stability under perturbation.

## What the runs falsify

They falsify only the naive finite-horizon claim that increasing `k` through the tested `r log r` multiples yields monotone, uniformly fast convergence, and the shortcut “initial/full component coverage immediately gives contraction.” These were not the frozen theorem.

## What the runs do not establish

- no asymptotic `r log r` upper bound;
- no superlinear lower bound;
- no fixed point, attractor, or basin certificate;
- no random-tensor transfer lemma;
- no phase transition.

Raw per-sweep and terminal data are in `outputs/trajectories.csv` and `outputs/terminal_runs.csv`; the complete predeclared aggregation is in `outputs/aggregate.csv` and `outputs/aggregate.md`.
