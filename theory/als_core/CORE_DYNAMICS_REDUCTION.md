# ALS-CORE-K0 core-dynamics reduction

**Evidence class:** exact deterministic algebra under stated nonsingular-Gram conditions.  
**Signal status:** the reduction is necessary infrastructure, not by itself a project signal.

## 1. Notation and dimensions

Let `A,B,C in R^{n x r}` be the frozen true factors and `X,Y,Z in R^{n x k}` the algorithmic factors. Let

```text
H_A=A^T A, H_B=B^T B, H_C=C^T C in R^{r x r}.
```

For same-shaped matrices, `circ` denotes entrywise product. For two factor matrices with `k` columns, `odot` denotes the columnwise Khatri--Rao product.

## 2. Exact mode update

The mode-1 unfolding is

```text
T_(1) = A (C odot B)^T.
```

The two standard Khatri--Rao identities are

```text
(Z odot Y)^T(Z odot Y) = (Z^T Z) circ (Y^T Y) =: G_X  in R^{k x k},
(C odot B)^T(Z odot Y) = (C^T Z) circ (B^T Y) in R^{r x k}.
```

If `G_X` is nonsingular, the frozen update is therefore

```text
X^+ = A [(C^T Z) circ (B^T Y)] G_X^{-1}.                 (1)
```

The `Y` and `Z` identities follow by cyclic permutation and use the already updated factors under the frozen Gauss--Seidel schedule.

### Consequence: exact span capture

Equation (1) gives `(I-Pi_A)X^+=0` exactly. Hence, whenever the three solves exist, after the first complete sweep

```text
X^1 in col(A),  Y^1 in col(B),  Z^1 in col(C).
```

The orthogonal complements are not merely contracted; they are annihilated by the corresponding first update. This is standard linear algebra and is not counted as a structural signal.

## 3. Exact closed recurrence after one sweep

Because normalized-Gaussian `A,B,C` have full column rank almost surely, write uniquely

```text
X^t=A P_t,  Y^t=B Q_t,  Z^t=C R_t,
P_t,Q_t,R_t in R^{r x k},   t>=1.
```

Define

```text
F_{U,V}(S,T)
 := [(H_U S) circ (H_V T)]
    [(S^T H_U S) circ (T^T H_V T)]^{-1}.                (2)
```

Then the frozen sequential sweep is exactly

```text
P_{t+1} = F_{B,C}(Q_t,R_t),
Q_{t+1} = F_{A,C}(P_{t+1},R_t),
R_{t+1} = F_{A,B}(P_{t+1},Q_{t+1}).                     (3)
```

Thus, conditional on nonsingular Grams, all post-capture dynamics are an `r x k` rational map depending on the random input only through `(H_A,H_B,H_C)`. Ambient dimension enters through the distribution/concentration of those Grams, not through additional state variables.

Equation (3) is exact for the frozen random tensor; it is not an orthogonal approximation.

## 4. Orthogonal pair-feature representation

### EXACT ORTHOGONAL PROXY RESULT

Set `H_A=H_B=H_C=I`. For `Q,R in R^{r x k}`, define

```text
K(Q,R) = [q_i tensor r_i]_{i=1}^k in R^{r^2 x k},
D       = [e_j tensor e_j]_{j=1}^r in R^{r^2 x r}.
```

Then

```text
K(Q,R)^T K(Q,R) = (Q^T Q) circ (R^T R),
D^T K(Q,R)       = Q circ R,
F(Q,R)           = D^T K(K^T K)^{-1}.                  (4)
```

If `Y=BQ,Z=CR` and `A,B,C` are orthonormal, the squared objective after the exact `X` update is

```text
min_P ||D^T-PK^T||_F^2
 = ||D^T(I-Pi_K)||_F^2
 = r - tr(D^T Pi_K D),                                  (5)
```

where `Pi_K=K(K^T K)^{-1}K^T`. This identifies the natural one-update order parameter: projection of the `r` diagonal atoms into the current pair-feature span, not merely whether every component has a largest-correlating column.

## 5. What the quadratic proof buys

If `k=r^2` and `K(Q,R)` is square and nonsingular, `Pi_K=I`; (5) is zero. The entire pair-feature space is spanned, so the next mode update can fit the tensor exactly without any prior component specialization. The 2025 proof supplies a tailored anticoncentration argument ensuring the analogous updated pair matrix is well conditioned at quadratic width.

When `k<r^2`, `Pi_K` cannot be the identity. Exact recovery could still occur if the **diagonal** subspace `col(D)` lies inside `col(K)`, but this is a special alignment condition; dimension counting alone does not create it. Sequential ALS would have to rotate `col(K(P_t,Q_t))` toward `col(D)` over multiple sweeps. This is precisely the missing multiround mechanism.

For `k>r^2`, once both factors lie in their true `r`-dimensional spans, `rank K<=r^2<k`, so the frozen unique-solve Gram is singular. This is why the target window is strictly below `r^2` and why the source parallel pseudoinverse theorem cannot be mixed with this algorithm.

## 6. Exact invariant support faces

### EXACT ORTHOGONAL PROXY RESULT

Let `S subset [r]`, `|S|=s`, set `k=s`, and let `E_S in R^{r x s}` select the coordinates in `S`. Then

```text
P=Q=R=E_S
```

is a fixed point of (3): each Gram is the identity and each update returns `E_S`. It represents only `sum_{j in S} e_j^{tensor 3}` and has relative loss

```text
sqrt((r-s)/r).                                           (6)
```

Moreover, for a missing row `j notin S`, the first updated row is

```text
(P^+)_{j,:} = (Q_{j,:} circ R_{j,:}) G^{-1}.
```

When `G^{-1}` remains bounded, simultaneous missing-coordinate perturbations enter quadratically; the Jacobian normal to this support face is zero. This is a local support-locking mechanism for `k=s<r`.

It is not the desired lower bound: `k<r` is already rank-infeasible, the full tangent/basin probability is not certified here, and the frozen target concerns `k` at least linear/superlinear in `r`.

## 7. Why orthogonal transfer is not automatic

### RANDOM-TENSOR TRANSFER — UNRESOLVED

For `H_B=I+E_B` and `H_C=I+E_C`, even a coefficient matrix supported on `S` gives, for `j notin S`,

```text
[(H_B Q) circ (H_C R)]_{j,:}
```

of order involving off-diagonal Gram leakage. The exact orthogonal support face is no longer invariant. More importantly, perturbing (2) costs inverse powers of the smallest Khatri--Rao Gram singular value. A valid transfer over polynomially many sweeps therefore needs both:

1. quantitative `H_M-I` concentration for the frozen random model; and
2. a uniform pathwise lower bound on all three core pair-design singular values plus a contraction margin.

Neither follows from small factor incoherence alone. No transfer lemma was proved in K0.

## 8. Scaling symmetry

The map is homogeneous: multiplying corresponding columns of two input factors changes the update through reciprocal scalings while leaving the represented CP tensor invariant under balanced triples. Raw factor norms can therefore be extreme without a large objective. Any proof must use scale-invariant pair subspaces/condition numbers or fix a gauge analytically; the frozen algorithm itself performs no rebalancing.

## 9. Decisive unresolved implication

The first non-skippable obligation is a multiround theorem of the following form:

```text
random post-capture core state at k=Theta(r log r)
  => diagonal projection/alignment grows despite the coupled Gram inverse
  => all pair Grams stay nonsingular and controlled
  => entry into a scale-invariant local contraction basin.
```

The exact recurrence exposes the obligation but does not prove it. Columns cease to be independent after one update, so a coupon-collector union bound is not a substitute.
