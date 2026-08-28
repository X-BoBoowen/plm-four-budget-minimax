# ALS-CORE-K0 source-model freeze

**Freeze time:** `2026-08-10T18:39:00.1415329+08:00`  
**Status:** `FROZEN AFTER PROTOCOL AND BEFORE ALGORITHM / TARGET / DERIVATION / SIMULATION`  
**Model label:** independent normalized-Gaussian third-order CP tensor.

## 1. Asymptotic parameters

- integer target rank `r >= 2`;
- ambient dimension `n >= r^3`;
- algorithmic rank `k` is frozen separately in the target file;
- confidence `delta in (0,1/4]`, with the theorem target restricted to `delta >= r^-3` so the proposed width remains polynomial;
- target relative accuracy `epsilon in (0,1/10)`.

The `n >= r^3` regime is an explicit source-native undercomplete random-instance subcase (`r << n`). It is chosen before any computation. It is stronger than the COLT paper's informal random-factor invitation and must be charged as an assumption, not attributed to the source theorem.

## 2. Tensor distribution

Independently for `j=1,...,r`, draw

```text
g^A_j, g^B_j, g^C_j iid~ N(0,I_n),
a_j = g^A_j / ||g^A_j||_2,
b_j = g^B_j / ||g^B_j||_2,
c_j = g^C_j / ||g^C_j||_2.
```

Let `A=[a_1 ... a_r]`, `B=[b_1 ... b_r]`, `C=[c_1 ... c_r]` and

```text
T = sum_{j=1}^r a_j tensor b_j tensor c_j.
```

All component weights are exactly one. There is no observation noise, smoothing adversary, missingness, or latent oracle. The learner receives the full tensor `T` and the integers `(r,k)`; it does not receive `(A,B,C)`.

This distribution is the open problem's expressly permitted random-factor subcase. It is not the general smoothed model and no result may be stated for that larger class without a new transfer proof.

## 3. Conditioning event used only in analysis

Define

```text
E_cond = {
  max(||A^T A-I||_op, ||B^T B-I||_op, ||C^T C-I||_op) <= 1/4,
  max_{j != l, M in {A,B,C}} |<m_j,m_l>| <= 4 sqrt(log(6r/delta)/n)
}.
```

The target probability is unconditional over the tensor and initialization. `E_cond` may be proved high probability and used in a proof, but the input is not rejection-sampled or conditioned on it. If its stated probability cannot be certified at `n>=r^3`, the positive route fails or must openly pay a stronger pre-frozen subregime; it may not silently condition the data.

## 4. Algorithmic access and initialization

- Input access is the full dense tensor, matching TensorLy `parafac`; an algebraically equivalent factorized MTTKRP is permitted only for validation because the validator knows the generated factors.
- The actual learner never sees the true factors or their Grams.
- Initialization is the exact TensorLy 0.9.0 `init='random'` law frozen in `ALGORITHM_FREEZE.md`, independent of the tensor.
- Probability statements include both the tensor draw and initialization.

## 5. Success and runtime semantics

At the end of a complete sequential sweep `t`, the output succeeds if

```text
||T - sum_{i=1}^k x_i^t tensor y_i^t tensor z_i^t||_F
    <= epsilon ||T||_F.
```

The target bounds the number of complete sweeps by `poly(r,log(1/epsilon),log(1/delta))`. Arithmetic runtime must also be polynomial in `n,k,r,log(1/epsilon),log(1/delta)` under a declared finite-precision linear-solve model. Simulation stopping and theorem success are distinct.

## 6. Nonuniqueness

The objective permits any rank-at-most-`k` exact or approximate representation. Scaling and permutation of columns are irrelevant. Extra columns may be zero, duplicate, split a component, or cancel, provided the final tensor objective satisfies the success condition. Component recovery, factor matching, and identification of the unique rank-`r` decomposition are not required.

Coverage/alignment metrics used in analysis are diagnostics, not additional success requirements.

## 7. Exclusions

- no orthogonality assumption;
- no exact `A^T A=B^T B=C^T C=I` except in a labeled proxy;
- no unequal weights in the main frozen model;
- no resampling, data splitting, spectral initialization, deflation, or factor oracle;
- no switch to fourth-order, symmetric, noisy, or overcomplete-true-rank tensors;
- no inference from the orthogonal proxy without a quantitative random-factor transfer.

## 8. Proxy and robustness tests

The exact diagonal tensor `sum_j e_j^{tensor 3}` and unequal positive component weights may be used only as proof-audit stress tests. They are outside the primary theorem distribution. A proxy success is not a source-problem success; a robust counterexample on the frozen random model is required for a certified negative conclusion.

## 9. Amendment rule

Immutable except for a dated append-only amendment that states whether any mathematical or computational result had already been observed. The model may not be changed to rescue the hypothesis.
