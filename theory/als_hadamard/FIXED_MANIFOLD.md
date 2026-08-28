# Local fixed manifold and tangent audit

## 1. Blockwise exact-decomposition manifold

Fix a support block `u`. Restrict its columns and rows to a `b x b^2`
triple `(P_u,Q_u,R_u)`. At the Walsh point,

`K_u=Q_u odot R_u`

is a square `b^2 x b^2` orthogonal matrix. Therefore, for every `(Q_u,R_u)`
in a sufficiently small open neighborhood for which `K_u` remains invertible,
there is a unique

`P_u=D_{b,(1)} K_u (K_u^T K_u)^(-1)`

that represents the block diagonal tensor `D_b` exactly. By continuity,
`P_u odot R_u` and `P_u odot Q_u` are also invertible in a smaller open
neighborhood. Exact representation plus these three unique solves makes every
such triple a sequential-ALS fixed point.

Embed each block triple back into its original block and keep all off-block and
missing-half rows zero. The product over `ell` blocks is a smooth local fixed
manifold `M`. It is a graph over the `Q_u,R_u` variables and has dimension

`dim M = ell(2 b b^2)=2 ell b^3`.

Every point of `M` represents exactly the first-half tensor and therefore has
the same positive relative loss `1/sqrt(2)` against `T_r`.

## 2. Symmetries and non-symmetry freedoms

- Per-column CP scalings are contained in `M`: two continuous scale parameters
  per column can be placed in `Q_u,R_u`, with `P_u` changing reciprocally.
- Column permutations are discrete copies, not tangent directions.
- `M` is much larger than scaling gauge. Because `Q_u odot R_u` is square and
  invertible, arbitrary sufficiently small changes of the `2b^3` entries of
  `(Q_u,R_u)` are allowed, with `P_u` reconstructed uniquely.
- General `GL(k)` column mixing is not a CP symmetry and is not counted as
  gauge.
- Cross-block mixing, support-changing rows, and missing-half rows are not
  parameters of `M`.

## 3. Differential of the CP representation

Let

`F(P,Q,R)=sum_j p_j tensor q_j tensor r_j`

and let `A=DF_*`. For a perturbation `(dP,dQ,dR)`,

`A(dP,dQ,dR)=sum_j [d p_j tensor q_j tensor r_j`

`+ p_j tensor d q_j tensor r_j + p_j tensor q_j tensor d r_j]`.

Inside one source block, `Q_u odot R_u` is a basis of the full ordered pair
space. Thus the `dP_u` contribution alone spans all `b^3` tensor coordinates
whose three indices lie in that block. Given arbitrary `(dQ_u,dR_u)`, there is
a unique `dP_u` canceling their first-order tensor change. The within-block
kernel has dimension `2b^3` and is exactly the tangent of the graph defining
`M`.

## 4. Why no omitted infinitesimal flex exists

Consider a row perturbation of a column belonging to block `u` whose varied
row lies outside `u`. Its first-order tensor coordinates have exactly two
indices in block `u` and the varied index outside. No variation of either of
the other two modes produces the same coordinate pattern: the equal-block pair
occurs in a different pair of modes. The relevant pair design is full rank, so
such a perturbation cannot cancel with another column perturbation.

The same argument applies to every factor and to rows in another support block
or the missing half. Hence every vector in `ker A` is block supported. Within
each block the previous unique-`dP` argument is exhaustive. Therefore

`ker DF_* = T_*M`

and

`dim ker DF_* = 2 ell b^3`.

This rules out hidden support-changing, block-mixing, missing-coordinate, or
nonintegrable infinitesimal center directions.

## 5. Rank and normal dimension

The full parameter dimension is

`N=3rk`.

The image consists of two disjoint coordinate types:

1. all three indices lie in one block: `ell b^3` coordinates;
2. exactly two indices lie in one block and the third is outside it:
   `3 ell b^2(r-b)` coordinates.

Thus

`rank DF_* = ell b^3+3 ell b^2(r-b)`

`=ell b^2(3r-2b)`,

and rank-nullity gives

`3rk = 2 ell b^3 + ell b^2(3r-2b)`.

The second summand is the complete dynamical normal dimension used in the
Jacobian audit.
