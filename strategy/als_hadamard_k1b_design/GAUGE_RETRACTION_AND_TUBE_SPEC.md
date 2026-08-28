# Gauge, retraction, and tube specification

**Status:** `DESIGN SPECIFICATION — NOT A CONSTRUCTION PROOF`.

## 1. Balanced local quotient

For column `j`, the continuous scaling action is

`(p_j,q_j,r_j) -> (alpha p_j, beta q_j, (alpha beta)^(-1) r_j)`.

On the local copy where all three columns have nonzero norm and fixed positive
correlation with their Walsh reference columns, choose the representative
satisfying

`sqrt(b)||p_j||_2=||q_j||_2=||r_j||_2`.

Writing `x=sqrt(b)||p_j||`, `y=||q_j||`, `z=||r_j||`, the positive balancing
scales are specified algebraically by `t=(xyz)^(1/3)`,
`alpha=t/x`, and `beta=t/y`; signs are fixed by the local correlation
convention. Column labels are fixed by the unique near-reference matching.
This canonicalization is an analysis chart only. The actual ALS map remains
the original unnormalized map.

The quotient deletes exactly `2k` continuous scaling directions. It does not
delete the remaining `2 ell b^3-2k` genuine overcomplete refactorization
tangents. Permutation and sign copies are discrete and are excluded only by
the local-copy convention.

Future execution must certify that the balancing and matching chart has
condition number bounded by a displayed polynomial and remains separated from
zero-column, sign-tie, and permutation-tie boundaries. Failure is fatal.

## 2. Explicit graph retraction candidate

In the balanced representative, let `Q_in,R_in` retain the rows in each
column's assigned source block and zero every other row. For block `u`, set

`K_u=Q_u odot R_u`,

`g_u(Q_u,R_u)=D_(1) K_u (K_u^T K_u)^(-1)`.

Define the graph projection

`pi_0(P,Q,R)=(g(Q_in,R_in),Q_in,R_in)`

with zero off-block and missing-half rows, and then take its quotient class.
This formula uses only the current point and the frozen block data; it does
not use a future ALS limit. At the base point its differential is designed to
equal the induced `J_*`: in-block `Q/R` changes receive the unique compensating
`P` change, while raw `P` and off-block/missing `Q/R` changes are removed.

Future execution would still have to verify the equality after quotient
canonicalization and uniformly on a patch. This verification is not supplied
by the design.

## 3. Adapted normal coordinate and norm

Use `z=[x-pi_0(x)]` in the balanced quotient chart, with the weighted norm

`||z||_*^2=||z_P||_F^2+b^(-1)(||z_Q||_F^2+||z_R||_F^2)`.

The weight reflects the exact base Hessian diagonal scales without calling
the Hessian a nonlinear metric theorem. The future audit must establish
polynomial equivalence to the infimum balanced Frobenius distance and bound
the obliqueness of the tangent/normal splitting. A radius stated only in a
rescaled coordinate whose equivalence constant is super-polynomial fails.

## 4. Candidate patch margins

A candidate local patch would impose, uniformly per block and per column:

- balanced column norms within fixed factors of their Walsh values;
- unique sign/permutation matching margins;
- `sigma_min(Q_u odot R_u)`, `sigma_min(P_u odot R_u)`, and
  `sigma_min(P_u odot Q_u)` bounded below by specified fractions of
  `1,1/sqrt(b),1/sqrt(b)`;
- an inverse-polynomial distance from every gauge-chart and Gram boundary.

Blockwise max bounds and global weighted Frobenius bounds must be related with
at most powers of `ell`, which are allowed only after being explicitly
rewritten as polynomials in `r,b,k`. The phrase “`L` fixed” cannot hide an
unconverted exponential in `b`.

## 5. Tube candidate and fatal boundary defect

The required candidate is

`T_rho={x: pi(x) in M_0, ||z(x)||_*<=rho(r,b,k)}`,

`rho(r,b,k)>=(r b k)^(-C_L)`.

With `pi_0`, normal contraction may coexist with a summable but nonzero change
of `pi_0(x_t)`. That is insufficient for invariance of a uniform tube over
every point of a bounded patch. Three apparent repairs are inadmissible:

1. a smaller initial patch and larger invariant patch changes the quantifier;
2. a radius tapering to zero at the boundary changes the tube form;
3. defining `pi(x)` as the eventual limit is circular.

An independently constructed invariant phase retraction could repair the
issue, but it introduces an unproved stable-foliation object beyond the
explicit graph projection. Under the PI rule that a kernel must be definable
without first solving a new lemma, this unresolved choice blocks a legal
uniform-patch tube design.

