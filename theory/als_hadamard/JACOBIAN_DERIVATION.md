# Complete one-sweep Jacobian derivation

## 1. One-block differential

For a mode update with current paired factors `U,V`, write

`K=U odot V`, `G=K^T K`, and `N=D_(mode) K`.

The unique update is `X^+=N G^(-1)`. At the fixed point `X^+=X`, and for
`dK=dU odot V+U odot dV`,

`dG=dK^T K+K^T dK`,

`dX^+ = (D_(mode)dK-X dG)G^(-1)`.

This formula is applied in the exact Gauss--Seidel order:

1. `(dQ,dR) -> dP^+`;
2. `(dP^+,dR) -> dQ^+`;
3. `(dP^+,dQ^+) -> dR^+`.

It is the analytic map implemented in the bounded validation. Automatic
differentiation is not used.

## 2. Hessian/Gauss--Seidel identity

Let

`f(P,Q,R)=1/2 ||T_r-F(P,Q,R)||_F^2`

and let `E=T_r-F(P_*,Q_*,R_*)` be the missing-half diagonal residual. In
general,

`nabla^2 f = (DF)^*DF - <E,D^2F>`.

Every term of `D^2F` contains one unperturbed factor. Every unperturbed factor
is supported in the first half, whereas `E` is supported only on diagonal
coordinates with all three indices in the missing half. Their inner product is
therefore zero, exactly. Hence

`H=nabla^2 f_*=(DF_*)^*DF_*`.

So `H` is positive semidefinite and

`ker H=ker DF_*=T_*M`.

Its three diagonal blocks are positive definite because the three pair Grams
are `I_k,b^(-1)I_k,b^(-1)I_k`. Differentiating the ordered block optimality
conditions gives exactly the block Gauss--Seidel error map for `H`.

This identifies why the Oseledets--Rakhuba--Uschmajew semidefinite-Hessian
lineage is relevant, but the multiplicity and tangent verification below are
specific to the Walsh construction.

## 3. Walsh coordinate decomposition

The image coordinates from `DF_*` split orthogonally into:

- **all-in-one-block cells:** all three mode variations can contribute and
  each individual block-to-cell map is invertible;
- **two-in-one-block cells:** exactly one mode variation contributes;
- **no-pair cells:** no first-order parameter variation contributes and hence
  these are not parameter-space Jacobian blocks.

On an all-in-one-block cell, the `P` update uniquely cancels the tensor change
created by `(dQ,dR)`. The linearized residual is then zero, so the subsequent
`Q` and `R` updates leave `(dQ,dR)` unchanged. In suitable scalar coordinates,
the block is similar to

```text
[ 0  -1/sqrt(b)  -1/sqrt(b) ]
[ 0       1            0     ]
[ 0       0            1     ].
```

It has eigenvalues `0,1,1` and is idempotent. On a two-in-one-block cell, the
sole contributing mode is set to zero by its unique update, giving a scalar
zero block.

## 4. Complete spectrum and multiplicities

The complete one-sweep Jacobian satisfies

`J_*^2=J_*`,

`range J_*=T_*M`, and the direct splitting

`R^(3rk)=T_*M direct-sum ker J_*`.

Consequently it is diagonalizable and its entire spectrum is

- eigenvalue `1`, algebraic and geometric multiplicity `2 ell b^3`;
- eigenvalue `0`, algebraic and geometric multiplicity
  `ell b^2(3r-2b)`.

There are no other eigenvalues and no Jordan blocks at either `0` or `1`.
Every unit multiplier has been matched to an explicit fixed-manifold tangent;
there is no unexplained center.

For `b=4,L=4`, `(ell,s,r,k)=(2,8,16,32)`, so the `1536`-dimensional Jacobian
has

- `1` with multiplicity `256`;
- `0` with multiplicity `1280`.

## 5. Sequential nonnormality

The projection is generally oblique. The displayed all-in-one-block cell has
operator norm at least `sqrt(1+2/b)>1`, achieved by equal `Q,R` perturbation
coordinates. Thus a one-sweep factor-space transient can occur even though the
normal spectrum is zero. Idempotence prevents repeated linear transient growth:
after one application the vector lies in the tangent range and subsequent
linear applications leave it fixed.

This distinction is why eigenvalues alone were not used to claim a nonlinear
basin.

## 6. Validation status

At `b=4,L=4`:

- three deterministic random directions agree with central finite differences
  to Euclidean error below `2e-7` at step `2e-6`;
- the analytic action is idempotent to error below `2e-11`;
- explicit missing-half and cross-block single-mode directions map to zero;
- an exact scaling-gauge tangent is fixed;
- the closed multiplicities sum to `1536`.

These floating checks corroborate, but do not replace, the exact block proof.
