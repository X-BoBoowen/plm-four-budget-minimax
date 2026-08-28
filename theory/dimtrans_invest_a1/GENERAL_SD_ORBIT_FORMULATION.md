# General `S_d` two-level orbit formulation

This is the algebra used by frozen Probe B.  It is an exact reduction of the
two-level family, not a theorem about all masses or all dimensions.

## 1. Mass, representations and trace

Use `d+1` categories, denominator `n`, and

\[
 p=(\underbrace{a,\ldots,a}_{d\text{ light}},b),\qquad b=1-da>0.
\]

On `1^perp`, the light-coordinate permutation group has two orthogonal
irreducible spaces

\[
 A=\{(x_1,\ldots,x_d,0):\sum_i x_i=0\},\qquad
 B=\operatorname{span}\{z\},\quad z=(1,\ldots,1,-d).
\]

Let `P_A,P_B` be the orthogonal projections.  Averaging any feasible dual
Gram over `S_d` leaves all orbit losses and the normalization unchanged, so a
lossless invariant dual has

\[
 G=uP_A+vP_B,\qquad u,v\ge0.
\]

Direct multiplication with `M(p)=diag(p)-pp^T` gives

\[
 \operatorname{tr}(P_AM)=(d-1)a,
 \qquad \operatorname{tr}(P_BM)=(d+1)ab,
\]

hence the dual normalization is

\[
 (d-1)au+(d+1)abv=1. \tag{1}
\]

The null `span{1}` mode is absent from both population variance and every
count error.

## 2. Count-orbit loss

For a legal count `k`, put

\[
 s=\sum_{i=1}^d k_i,\qquad h=\sum_{i=1}^d k_i^2,
 \qquad k_{d+1}=n-s.
\]

Projecting `k/n-p` gives

\[
 \lVert P_A(k/n-p)\rVert^2={dh-s^2\over dn^2},
\]

and, using `||z||^2=d(d+1)`,

\[
 \lVert P_B(k/n-p)\rVert^2=
 {d+1\over dn^2}(s-dna)^2.
\]

Therefore the exact orbit loss is

\[
 \ell_{s,h}(u,v)=
 {u(dh-s^2)\over dn^2}
 +{v(d+1)(s-dna)^2\over dn^2}. \tag{2}
\]

This specializes at `d=n` to the DIMTRANS-K0 formula.

## 3. Exact finite reduction in `h`

Write `s=qd+r`, `0<=r<d`.  Among nonnegative integer `d`-tuples with sum
`s`,

\[
 h_{\min}(s;d)=r(q+1)^2+(d-r)q^2. \tag{3}
\]

Indeed, if two coordinates satisfy `k_i>=k_j+2`, replacing them by
`k_i-1,k_j+1` changes their squared sum by
`-2(k_i-k_j)+2<0`.  Repeating terminates exactly when every pair differs by
at most one, which forces `r` entries `q+1` and `d-r` entries `q`.  Since
`u>=0`, Equation (2) is minimized at (3) for fixed `s`.  Thus checking
`s=0,...,n` is exact; it is not a grid approximation over counts.

## 4. Exact one-dimensional envelope

Let

\[
 \theta=(d-1)au\in[0,1],\qquad
 u={\theta\over(d-1)a},\qquad
 v={1-\theta\over(d+1)ab}.
\]

For each `s`, substituting (3) into (2) produces an affine rational function
`L_s(theta)`.  The invariant dual value is

\[
 C_{d,n}(a)=\max_{0\le\theta\le1}\min_{0\le s\le n}L_s(\theta). \tag{4}
\]

The lower envelope is concave and piecewise linear.  Its maximum occurs at
`theta=0`, `theta=1`, or an intersection of two rational lines.  The Probe B
implementation constructs the exact lower-envelope breakpoints with
`fractions.Fraction` and compares them exactly.  Hence every reported
fixed-`(d,n,a)` value is symbolic rational, not a floating or gridded
optimization in `theta`.

Inherited symmetrization and finite-SDP minimax duality identify (4) with the
pointwise categorical SDP value for this symmetric mass.  Probe B still
samples only the frozen finite set of `a` values, so its maximum over those
values is not a continuum maximum over all masses.

## 5. Verification anchors

At `(d,n,a)=(4,4,3/25)`, the exact envelope returns

\[
 (u,v)=\left({175\over76},{125\over228}\right),\qquad
 C_{4,4}(3/25)={263\over1824},
\]

with active `s=(1,2)`, exactly reproducing DIMTRANS-K0/A0.  Independent test
code enumerates every pairwise line intersection for two cells and agrees
with the lower-envelope implementation.  Floating conversion is reported
only as a readable duplicate of the rational value.

