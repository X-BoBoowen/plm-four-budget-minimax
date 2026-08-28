# Rare-face covariance-domination lemma

Status: `EXACT SYMBOLIC PROOF — PI-SUPPLIED CANDIDATE VALID AS STATED`.

## Theorem

Let `n>=4`, `c=1/(2n-1)`, and let

\[
p_0\ge p_1\ge p_2>0,\qquad
p_2\le\frac1{2n},\qquad
p_1+p_2>\frac{2n-1}{n^2}.
\]

Define

\[
\mu=(1+c)p_1,\quad x=n\mu,\quad a=\lfloor x\rfloor,
\quad\theta=x-a.
\]

Choose the two legal count vectors

\[
q^{(0)}=(1-a/n,a/n,0),\qquad
q^{(1)}=(1-(a+1)/n,(a+1)/n,0)
\]

with probabilities `1-theta` and `theta`.  Then

\[
\mathbb E[(q-p)(q-p)^T]\preceq cM(p).
\]

The same conclusion holds at the overlap boundary
`p_1+p_2=(2n-1)/n^2`.

## 1. Count legality

Ordering gives `p_0>=p_1`, hence `2p_1+p_2<=1` and in particular
`p_1<=1/2`.  Therefore

\[
x=n(1+c)p_1\le \frac{n^2}{2n-1}<n.
\]

Thus `a<=n-1` and `a+1<=n`.  Both counts are nonnegative, integer, sum to
`n`, and use only original atoms 0 and 1.  Those atoms have positive mass
because `p_0>=p_1>=p_2>0`; repetition is legal in the inherited selection
model.

## 2. Exact centered moment

Let `Y=q_1`.  Two-point floor/ceiling rounding gives

\[
\mathbb EY=\frac{a(1-\theta)+(a+1)\theta}{n}
=\frac{x}{n}=\mu,
\qquad
\operatorname{Var}(Y)=\frac{\theta(1-\theta)}{n^2}.
\]

In edge coordinates `(p_1,p_2)`, `q-p=(Y-p_1,-p_2)`.  Since
`mu-p_1=cp_1`, the complete centered second moment is

\[
S=\begin{pmatrix}
\theta(1-\theta)/n^2+c^2p_1^2 & -cp_1p_2\\
-cp_1p_2 & p_2^2
\end{pmatrix}.
\]

This is a centered second moment about `p`, not the covariance of the biased
law.

The target matrix is

\[
cM(p)=c\begin{pmatrix}
p_1(1-p_1)&-p_1p_2\\
-p_1p_2&p_2(1-p_2)
\end{pmatrix}.
\]

Consequently the slack `D=cM(p)-S` is diagonal.  No diagonal-to-PSD shortcut
is used: diagonality is an exact off-diagonal cancellation.

## 3. Second diagonal

\[
D_{22}=p_2[c-(1+c)p_2].
\]

Because `p_2>0`, this is nonnegative exactly when

\[
p_2\le\frac{c}{1+c}=\frac1{2n}.
\]

At `p_2=1/(2n)` it is exactly zero.

## 4. First diagonal

Substituting `p_1=x/[n(1+c)]` and `c/(1+c)=1/(2n)` gives

\[
D_{11}
=\frac{x(n-x)}{2n^3}-\frac{\theta(1-\theta)}{n^2}.
\]

Thus `D_11>=0` is equivalent to

\[
2n\theta(1-\theta)\le x(n-x).\tag{RF}
\]

The hypotheses imply

\[
p_1>\frac{2n-1}{n^2}-\frac1{2n}
=\frac{3n-2}{2n^2},
\]

and hence

\[
L:=\frac{3n-2}{2n-1}<x\le
U:=\frac{n^2}{2n-1}.
\]

At the dominant boundary, the first inequality becomes non-strict.  Since
`x(n-x)` is concave, its minimum on `[L,U]` occurs at an endpoint.  Direct
subtraction from `n/2` gives

\[
L(n-L)-\frac n2
=\frac{8n^3-28n^2+27n-8}{2(2n-1)^2}>0
\]

for `n>=4`: the numerator is at least
`4n^2+27n-8>0` because `8n-28>=4`.  Likewise

\[
U(n-U)-\frac n2
=\frac{n(2n^3-6n^2+4n-1)}{2(2n-1)^2}>0,
\]

because `2n^2(n-3)+4n-1>0`.  Therefore

\[
x(n-x)>\frac n2\ge2n\theta(1-\theta),
\]

where the last inequality uses `theta(1-theta)<=1/4`.  This proves (RF).

For the smallest budget `n=4`, the endpoint products are
`L(4-L)=180/49>2` and `U(4-U)=192/49>2`, independently checking the
potentially weakest case.

## 5. Boundary and geometry audit

- `p_2=1/(2n)`: `D_22=0`, while `D_11>0` under the interval proof.
- `p_1+p_2=T_n`: the non-strict lower endpoint still yields (RF), so the
  candidate overlaps the dominant-corner certificate.
- mass ties: no division by a mass difference is used.
- `p_2->0+`: the law and slack converge to the correct active-face formula;
  at zero mass the third category is deleted and never selected.
- rank-one or anisotropic geometries: `D` is PSD in Loewner order, so
  `tr(GD)>=0` for every `G>=0` without a condition-number assumption.
- floor crossings: at `theta=0` one weight vanishes; the adjacent formula has
  the same deterministic count, so there is no discontinuity in the law.

## 6. Corollary — exact unresolved-domain reduction

Together with the inherited dominant-corner theorem, every ordered mass with
`p_2<=1/(2n)` satisfies (CD).  Hence all unresolved masses lie in

\[
\mathcal C_n=
\left\{p_0\ge p_1\ge p_2\ge\frac1{2n},\ \sum_i p_i=1\right\}.
\]

This corollary closes the entire smallest-mass regime for every `n>=4`.

## 7. Independent verification

`validation/planarsel_k2/planarsel_k2_certificates.py` recomputes the law,
full centered moment, target, slack, determinant and scalar margin with exact
fractions.  Regression tests include the rare threshold, dominant overlap,
smallest budget and out-of-domain rejection.  The proof above, rather than
the finite tests, carries the universal quantifiers.
