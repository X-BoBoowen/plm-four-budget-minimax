# Tangent and normal decomposition

Let `p=d+2`.  Before normalization, `(c,q)` has `m+p` coordinates and one
positive scale gauge.  Therefore

\[
\dim \mathcal C_+=p+m-1,\qquad
\operatorname{codim}\mathcal C_+=mp-(p+m-1)=(m-1)(p-1).
\]

For the frozen `d=1,m=2` model, ambient dimension is `6`, manifold dimension
is `4`, and codimension is `2`.

At the symmetric point `c=(1,...,1)`, a normalized ratio velocity
`gamma=(gamma_1,...,gamma_m)` obeys `sum_j gamma_j=0`.  Differentiating
`q_j=c_jq` in the ratio direction gives

\[
\delta q_j=\gamma_jq.
\]

This is precisely the standard-representation vector `q` in each K0 symmetry
block.  K0's exact samplewise identity
`M_i(q_t)q_t=q_{t+1}` therefore transports a tangent ratio-splitting direction,
not a physical normal direction.  At a periodic return it yields the exact
tangent multiplier one.

There is no canonical Euclidean normal compatible with all positive-homogeneous
gauges.  K1 consequently uses the intrinsic invariant-line quotient

\[
N_q=\mathbb R^p/\operatorname{span}\{q\}.
\]

This quotient has dimension `p-1`, matching the per-standard-block codimension.
The quotient is formed only after the invariant-line identity has been proved.

**Verdict:** G3 tangency and dimension statements are `EXACT PROOF`.

