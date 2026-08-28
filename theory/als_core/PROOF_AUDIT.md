# ALS-CORE-K0 proof audit

## 1. Exact-update lemma

**Claim.** If the frozen mode-1 Khatri--Rao Gram is nonsingular, equation (1) in `CORE_DYNAMICS_REDUCTION.md` is the unique TensorLy update and its orthogonal-to-`col(A)` component is zero.

**Line audit.**

1. `T_(1)=A(C odot B)^T`: dimensions `n x r` times `r x n^2` give `n x n^2`.
2. `Z odot Y` has dimensions `n^2 x k`.
3. Mixed-product identity gives `(C odot B)^T(Z odot Y)=(C^T Z) circ (B^T Y)`, dimensions `r x k`.
4. The design Gram is `(Z^T Z) circ (Y^T Y)`, dimensions `k x k`, positive semidefinite.
5. Nonsingularity makes the least-squares minimizer unique and the TensorLy right solve equals multiplication by its inverse.
6. Left factor `A` proves exact span capture.

**Independent check.** A tiny explicit `n=5,r=2,k=3` tensor/unfolding test agreed with the factorized update to `1e-9` relative/absolute tolerance.

## 2. Closed-recurrence lemma

**Claim.** After the first complete sweep, the coefficient recurrence (3) is exact.

**Line audit.**

1. Normalized Gaussian factor matrices have rank `r` almost surely when `n>=r`; coefficients are unique.
2. Substitute `Y=BQ,Z=CR` into the exact update.
3. `B^T Y=H_B Q`, `Y^T Y=Q^T H_B Q`, and cyclic analogues.
4. Gauss--Seidel order uses `P_{t+1}` in `Q_{t+1}` and both new coefficients in `R_{t+1}`.
5. No independence is asserted after substitution.

**Failure boundary.** A singular Gram ends the frozen algorithm; the recurrence is not extended by continuity or pseudoinverse.

## 3. Orthogonal projection lemma

**Claim.** In the orthogonal proxy, one block residual equals the distance of the diagonal target matrix to the current pair-feature column space.

**Line audit.**

1. The pair column for algorithmic component `i` is `q_i tensor r_i` in `R^{r^2}`.
2. Its Gram entry is `<q_i,q_l><r_i,r_l>`, matching the Hadamard Gram.
3. The target's `j`th row uses `e_j tensor e_j`, producing `D^T K=Q circ R`.
4. Ordinary full-column-rank least squares yields `P=D^T K(K^T K)^{-1}`.
5. The residual is right projection by `I-Pi_K`; Pythagoras gives equation (5).

This proves why a full `r^2` pair span is sufficient. It does not prove it is necessary for multiround convergence.

## 4. Support-face lemma

**Claim.** For orthogonal factors and `k=s<r`, selected-coordinate factors `E_S` form a positive-loss fixed point with zero first derivative in missing-coordinate directions.

**Line audit.**

1. With `P=Q=R=E_S`, all relevant Hadamard Grams are `I_s`.
2. Same-row products return `E_S`, so all three block updates fix the point.
3. Orthogonality makes target components mutually Frobenius-orthogonal; omitting `r-s` unit components gives squared residual `r-s` and tensor norm squared `r`.
4. A missing row in the numerator is a product of the two corresponding missing rows, hence quadratic; multiplication by a bounded inverse preserves second order.

**Not proved.** Full tangent stability, a quantitative basin, nonvanishing random-init probability, `k>=r`, or persistence under random-factor Gram leakage.

## 5. Boundary and adversarial cases

| Case | Result |
|---|---|
| `r=1,k=1` | one complete sequential sweep exactly fits in exact arithmetic when the scalar design products are nonzero; unit test reaches machine precision |
| `r=2` | all formulas valid; finite trajectories show both success and slow/positive-loss behavior, no theorem inferred |
| `k<r` | generic rank obstruction; exact support-face proxies exist |
| `k=r` | zero-loss representations exist; simulations show subset-like swamps, but no certified basin |
| `r<k<r^2` | core pair Gram can be full column rank; global solutions exist; central regime unresolved |
| `k=r^2` | a full pair-feature basis can give exact next-block fit; sanity grid hits machine precision in 19/20 three-sweep runs |
| `k>r^2` | after span capture, any `r^2 x k` pair matrix has rank `<k`, so the frozen unique solve becomes singular |
| exact orthogonal | recurrence/projection/support results exact |
| small true-Gram perturbation | support invariance is broken; no uniform transfer without inverse bounds |
| unequal weights | target diagonal columns are weighted; not covered by the primary proof route |
| singular initialization | frozen solve fails; probability zero initially under continuous draws when the pair design can have full column rank |
| column rescaling | objective invariant under balanced CP scaling, but raw Gram spectra change; analysis must quotient/fix gauge |

## 6. Numerical and symbolic verification

- Expected-failure test log proves tests preceded implementation.
- Seven post-implementation tests pass.
- Analytic loss equals explicit dense reconstruction on a tiny instance.
- Factorized update equals explicit unfolding least squares on a tiny instance.
- A deliberately duplicate design raises `LinAlgError`; no pseudoinverse repair occurred.
- All 456 frozen trajectories completed without solve/nonfinite failure.

These checks validate implementation/algebra at tested precision only.

## 7. Most likely failure points if Candidate P is false

1. component coverage does not control diagonal subspace projection;
2. dependent Gram inverses create slow/neutral directions at overcomplete zero-loss manifolds;
3. the induced core state is not equivalent to independent coupon tickets;
4. true-Gram leakage destabilizes an orthogonal alignment argument over polynomial time;
5. uniform-positive initialization biases scaling and pair geometry;
6. no uniform nonsingularity margin exists below `r^2`.

## 8. Audit verdict

The exact lemmas are correct within their explicit nonsingularity/proxy scope. They do not cross the central alignment-amplification obligation. Candidate P and Candidate N remain unproved.
