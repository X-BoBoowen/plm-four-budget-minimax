# ALS-CORE-K0 positive-route audit

**Target:** Candidate theorem P.  
**Disposition:** unresolved at the first multiround alignment implication.

## Route ledger

### Step 1 — Exact update

Completed. Each mode update equals the true-factor matrix times an explicit cross-Gram/Hadamard numerator and the inverse Khatri--Rao Gram. Dimensions and the direct unfolding implementation agree in the tiny-instance test.

### Step 2 — True-factor coordinates

Completed. After one complete sweep, all three iterates lie exactly in their corresponding true spans, conditional on the unique solves existing.

### Step 3 — Closed core dynamics

Completed. Equations (2)--(3) in `CORE_DYNAMICS_REDUCTION.md` give an exact `r x k` rational recurrence depending on the input through the three true Grams.

### Step 4 — Identify the `r^2` proof cost

Completed. The source proof obtains a full `r^2` pair-feature span, making the diagonal target automatically representable in the next mode. At `k<r^2`, sequential dynamics must learn a special diagonal-aligned subspace; dimension alone cannot do it.

### Step 5 — Candidate order parameter

For the orthogonal proxy, define

```text
alpha(Q,R) = (1/r) tr(D^T Pi_{K(Q,R)} D) in [0,1].
```

By the exact projection identity, `1-alpha` is the normalized squared residual immediately after the corresponding mode update. A random-model analogue uses Gram-whitened pair features. Auxiliary diagnostics are diagonal/off-diagonal pair energy, pair-Gram conditioning, and component coverage.

`alpha` is natural and noncircular: it is defined from the current pair-feature subspace before the mode update, and exactly controls that block's least-squares residual in the orthogonal case.

### Step 6 — Required amplification lemma

The route needs a theorem such as

```text
1-alpha(P_{t+1},Q_{t+1})
 <= (1-gamma_r)[1-alpha(P_t,Q_t)]
```

outside a controlled exceptional event, together with `gamma_r>=1/poly(r)`, pathwise Gram lower bounds, and a basin-entry statement at `k>=C r log(r/delta)`.

This implication was not proved.

## Why the coupon argument is insufficient

The desired `r log r` scaling suggests coupon coverage, but exact ALS columns are not independent tickets:

- every update couples all columns through one inverse `k x k` Gram;
- post-update columns are dependent rational functions of the same initialization;
- a column can migrate, split, cancel, or encode off-diagonal pair features;
- initial largest correlation does not determine its future component;
- full component-coverage diagnostics do not imply small off-diagonal energy or objective contraction.

The preregistered trajectories illustrate the logical gap: for random `r=10`, median coverage was already `1` by sweep 10 at `k=24`, yet median loss remained `1.13e-2` and was `3.04e-3` at sweep 30. This is floating-point evidence, not a counterexample, but it directly rejects the proposed shortcut “coverage implies contraction.”

## Conditioning and dependence barrier

At `r=10`, final outgoing pair-Gram median condition numbers in the primary grid were approximately `4e2` at `k=18` and between `1e3` and `2e3` for larger tested widths. Loss continued to decrease, so this is not a numerical-failure certificate. It shows that an amplification proof must control the inverse jointly with alignment; a near-isometry argument based on fresh independent Khatri--Rao columns is unavailable after the first sweep.

## Local contraction

Generic local CP-ALS convergence results assume a suitable isolated/nondegenerate optimum modulo scaling. The overparameterized zero-loss set is non-isolated and may approach singular pair Grams through split/duplicate columns. K0 did not establish a scale-fixed basin with uniform contraction for the frozen `k>r` map. Therefore even an alignment increase would still need a precise basin-entry criterion.

## Random-tensor transfer

The recurrence itself is exact for the random model, but using an orthogonal proxy proof would require perturbation control proportional to inverse Gram gaps over all sweeps. The frozen `n>=r^3` gives small true-Gram deviations with high probability, but no pathwise Lipschitz/contraction certificate was obtained.

## Positive verdict

No certified subquadratic convergence theorem was obtained. Existing exact work passes the reduction stage but stops before the central nonstandard lemma. The finite trajectories are compatible with slow convergence at several `r log r` widths and cannot establish or falsify Candidate P.
