# ALS-CORE-K0 hostile falsifier

**Scope:** identical frozen update/model/init semantics unless explicitly labeled orthogonal proxy.  
**Disposition:** no certified superlinear same-model obstruction.

## 1. Exact certificates obtained

### Rank infeasibility (`k<r`)

For a generic frozen rank-`r` tensor, a rank-at-most-`k<r` CP model cannot attain zero objective. This is an exact but trivial obstruction outside the intended superlinear regime.

### Orthogonal support-locking faces (`k=s<r`)

`CORE_DYNAMICS_REDUCTION.md` gives exact fixed points supported on any `s` of the `r` diagonal components, with relative loss `sqrt((r-s)/r)` and quadratic normal leakage. This isolates a missing-component mechanism but remains an orthogonal, rank-infeasible proxy result.

Neither certificate supports Candidate N at `k=Theta(r log r)`.

## 2. Preregistered hostile observations

### HEURISTIC ONLY

For the primary random model at `k=r`, many 30-sweep runs settled at losses numerically close to

```text
sqrt(m/r),  m=1,2,3,
```

with the coverage diagnostic missing the corresponding number of components and the source-default stagnation rule firing. Examples include median `0.4082` for `r=6`, `0.3536` for `r=8`, and `0.4472` for `r=10`. The orthogonal proxy showed the same pattern.

This is strong evidence for component-subset swamps/degenerate limits at linear width, but it is not a valid negative certificate because no exact finite fixed point, basin probability, asymptotic stability, or random-Gram perturbation theorem was supplied.

### Width near `r log r`

At `r=10`, all tested `k=18,24,35,47` runs remained above `1e-6` at 30 sweeps, with median final losses `9.29e-4`, `3.04e-3`, `7.78e-3`, and `7.58e-3`. They were still generally decreasing and had no numerical solve failures. Larger width was not monotonically faster. This does not distinguish eventual convergence from a positive-loss attractor.

## 3. Candidate mechanisms attacked

| Mechanism | Evidence | Fatal missing obligation |
|---|---|---|
| initial missing coupon | subset-like plateaus at `k=r` | columns can migrate; no pathwise preservation at `k~r log r` |
| duplicate occupancy | duplicates grow with `k` in the diagnostic | diagnostic tie/argmax is not a dynamical invariant |
| exchangeable fixed point | no exact full-rank positive-loss point constructed | must solve all three block normal equations and prove stability |
| stable cycle | none found/certified | finite non-hit is not exclusion |
| singular Gram | no numerical failure in 456 preregistered trajectories | must prove positive-probability exact/pathwise singularity, not high condition number |
| off-diagonal noncontraction | large widths retained substantial off-diagonal energy | energy decreased slowly; no nonzero asymptotic lower bound |
| scaling blow-up | extreme column-scale imbalance was observed | scaling is gauge-dependent; represented-tensor stability not characterized |
| orthogonal success/random failure | the two grids were qualitatively similar | no separation certificate |

## 4. Why no lower theorem follows

Candidate N requires a stable positive-loss event with nonvanishing random-init probability in the same normalized-Gaussian model and polynomial horizon/asymptotic conclusion. The exact support faces occur at `k<r`; the empirical subset phenomenon at `k=r` was not converted into a certified attractor; the `r log r` trajectories were still contracting. No probability lower bound or perturbation-stable basin was established.

Therefore `CERTIFIED SUPERLINEAR VANILLA-ALS OBSTRUCTION` is not available.

## 5. Strongest future falsifier obligation

The most decisive bounded next object would be an explicit nonsingular core fixed point or stable cycle at `k>=r` with:

1. positive orthogonal objective;
2. a scale-quotiented spectral-radius bound below one;
3. persistence for `H_A,H_B,H_C` in an `O(1/r)` neighborhood of identity;
4. a basin whose frozen induced core-initialization probability is bounded below independently of `r` (or decays slowly enough for the target claim).

Constructing that object and proving its basin is not completed here and would be a new proof kernel, not an automatic continuation.
