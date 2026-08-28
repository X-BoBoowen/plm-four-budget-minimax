# Parametric primal-dual certificate

## Theorem

For every integer `n>=4`, define `a_n,b_n,x_{1,n},x_{2,n},u_n,v_n,c_n`
by Equations (5)--(7) of `ENVELOPE_DERIVATION.md`.  Then the frozen
categorical SDP at `p_n=(a_n,...,a_n,b_n)` has value exactly `c_n`, attained
by a two-orbit primal law and by `G_n=u_nP_A+v_nP_B`.

## Dual certificate

`D_4=152>0` and

\[
 D_{n+1}-D_n=15n^2-9n-4>0
\]

for `n>=4`.  All denominators are therefore positive.  The numerators in
`a_n,b_n,u_n,v_n` are positive, so `0<a_n<1/n` and `u_n,v_n>0`; the inequality
`a_n<1/n` is exactly `5n^2-5n-8>0`.

Direct substitution gives

\[
 \operatorname{tr}(G_nM(p_n))=1.
\]

For integer `s`, `(s-1)(s-2)>=0`.  Since
`5n^2-15n-16` equals `4` at `n=4` and increases by `10(n-1)`, Equation (8)
proves every orbit inequality.  Equality occurs exactly at `s=1,2`.
PSD follows from `u_n,v_n>0` and the orthogonality of `P_A,P_B`.

## Primal certificate

For `r=1,2`, take the uniform orbit consisting of all counts that put one
copy on each member of an `r`-subset of the light categories and the
remaining `n-r` copies on the heavy category.  Give these orbits total
weights `x_{1,n}` and `x_{2,n}`.  Thus each `s=1` count has weight

\[
 w_{1,n}=x_{1,n}/n,
\]

and each `s=2` count has weight

\[
 w_{2,n}=2x_{2,n}/[n(n-1)].
\]

The two totals sum to one by exact numerator identity.  The second is
positive.  The first numerator is positive at `n=4` and its forward
difference is `4n(25n^2-46)>0`; hence all single-count weights are positive.

An `s=r` orbit moment is invariant.  Its eigenvalues are

\[
 \lambda_{A,r}={r(n-r)\over n^3(n-1)},\qquad
 \lambda_{B,r}={n+1\over n^3}(r-n^2a_n)^2.
\]

Substitution gives independently

\[
 x_{1,n}\lambda_{A,1}+x_{2,n}\lambda_{A,2}=c_na_n,
\]

\[
 x_{1,n}\lambda_{B,1}+x_{2,n}\lambda_{B,2}
 =c_n(n+1)a_nb_n.
\]

The moment and `M(p_n)` both vanish on `span{mathbf1}`; `A+B` is all of
`mathbf1^perp`, so no subspace is omitted.  Therefore the exact matrix
identity is

\[
 S_{\alpha_n}=c_nM(p_n).
\]

The primal upper bound and dual lower bound match, proving the stated point
value without claiming the global value of `F(n,n)`.

## A0 recovery and readable next cases

| `n` | `a,b` | `x_1,x_2` | `u,v` | `c` |
|---|---|---|---|---|
| 4 | `3/25,13/25` | `322/475,153/475` | `175/76,125/228` | `263/1824` |
| 5 | `29/375,46/75` | `103/132,29/132` | `24375/10208,9375/10208` | `293/2552` |
| 6 | `17/315,71/105` | `1982/2373,391/2373` | `9765/3842,4725/3842` | `2173/23052` |

At `n=4`, `w_1=161/950` on each of four counts and `w_2=51/950` on each
of six counts, exactly reproducing A0.
