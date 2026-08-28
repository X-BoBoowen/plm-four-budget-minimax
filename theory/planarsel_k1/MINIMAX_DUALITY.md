# Exact minimax and covariance-domination equivalence

## Verdict

The proposed equality is **exactly true for every interior three-category
mass vector and every integer `n>=1`**.  On a proper face it remains true
after reducing both the covariance and the count grid to that active face.
Writing the unreduced two-dimensional formula with singular `M` is not a
valid compact minimax problem and is not used.

## Interior theorem

Fix `p_i>0`, `sum_i p_i=1`, and use coordinates `(p_1,p_2)`.  Then

\[
 M=\begin{pmatrix}p_1(1-p_1)&-p_1p_2\\
 -p_1p_2&p_2(1-p_2)\end{pmatrix}
\]

is positive definite because `det M=p_0p_1p_2>0`.  For the finite set
`Q=Gamma_n`, put `A_q=(q-p)(q-p)^T` in these coordinates and
`B_q=M^{-1/2}A_qM^{-1/2}`.  Then

\[
 \sup_{G\succeq0,\operatorname{tr}(GM)=1}
 \min_{q\in Q}\operatorname{tr}(GA_q)
 =\min_{\alpha\in\Delta(Q)}
 \lambda_{\max}\!\left(\sum_q\alpha_qB_q\right).\tag{1}
\]

The infimum in the prompt is therefore a minimum.

## Proof

The congruence

\[
 H=M^{1/2}GM^{1/2},\qquad
 G=M^{-1/2}HM^{-1/2}
\]

is a bijection between

\[
 \mathcal H=\{H\succeq0:\operatorname{tr}H=1\}
\]

and the original normalized `G`-domain.  The set `H` is nonempty, convex,
closed, and bounded, hence compact.  The probability simplex `Delta(Q)` is
also nonempty, convex, and compact.  Moreover

\[
 \min_{q\in Q}\operatorname{tr}(HB_q)
 =\min_{\alpha\in\Delta(Q)}
 \sum_q\alpha_q\operatorname{tr}(HB_q),
\]

because a linear function on a finite simplex attains its minimum at a
vertex.  The payoff is continuous and bilinear.  The finite-dimensional
von Neumann minimax theorem (equivalently Sion's compact-convex minimax
theorem) gives

\[
 \max_{H\in\mathcal H}\min_{\alpha\in\Delta(Q)}L(H,\alpha)
 =\min_{\alpha\in\Delta(Q)}\max_{H\in\mathcal H}L(H,\alpha).
\]

For any symmetric `S`,

\[
 \max_{H\succeq0,\operatorname{tr}H=1}\operatorname{tr}(HS)
 =\lambda_{\max}(S),
\]

by the spectral decomposition (the upper bound is `S<=lambda_max(S)I`, and
equality is attained by a rank-one projector onto a top eigenvector).  Taking
`S=sum_q alpha_q B_q` proves (1).  This also proves attainment on both sides;
no closure or hidden semicontinuity step remains.

For completeness, the original normalized `G`-domain is itself compact when
`M` is positive definite: `tr(G)<=1/lambda_min(M)` and the constraints are
closed.  Thus the congruence does not conceal a missing compactness argument.

## Exact covariance-domination equivalence

For any `c>=0`, the common value in (1) is at most `c` if and only if there is
an `alpha in Delta(Q)` such that

\[
 \sum_q\alpha_qB_q\preceq cI.
\]

Congruencing by `M^{1/2}` gives the logically equivalent statement

\[
 \exists\alpha\in\Delta(Q):\qquad
 \sum_q\alpha_qA_q\preceq cM.\tag{2}
\]

Thus (CD), with `c=1/(2n-1)`, is necessary and sufficient for the scalar
uniform-in-geometry inequality.  It is not merely a sufficient randomized
certificate.  No unbiasedness is required: the left side is the centered
second moment about `p`, equal to covariance plus the outer product of the
bias.

## SDP pair and independently checkable witnesses

The common value is the optimum of

\[
\begin{array}{ll}
\text{maximize}_{H,t}&t\\
\text{subject to}&H\succeq0,\quad\operatorname{tr}H=1,\\
&\operatorname{tr}(HB_q)\ge t\quad(q\in Q),
\end{array}\tag{P}
\]

and of

\[
\begin{array}{ll}
\text{minimize}_{\alpha,z}&z\\
\text{subject to}&\alpha_q\ge0,\quad\sum_q\alpha_q=1,\\
&\sum_q\alpha_qB_q\preceq zI.
\end{array}\tag{D}
\]

The displayed minimax proof supplies strong duality without relying on solver
status.  An independent exact certificate reports:

1. primal eigenvalue residual `lambda_min(H)>=0` and `tr(H)-1=0`;
2. every primal slack `g_q=tr(HB_q)-t>=0`;
3. dual coefficient residuals `alpha_q>=0` and `sum alpha_q-1=0`;
4. dual matrix slack `Z=zI-sum alpha_q B_q>=0`, checked by its two principal
   minors;
5. objective gap `z-t=0`;
6. complementary residuals `alpha_q g_q=0` and `tr(HZ)=0`.

For rational `p`, it is preferable to avoid matrix square roots.  The same
certificate is checked in original coordinates with `G>=0`, `tr(GM)=1`,
`tr(GA_q)>=t`, and `S=sum alpha_q A_q<=zM`; all entries and `2x2` principal
minors are then rational.

## Caratheodory support audit

Vectorize a symmetric `2x2` matrix as `(S_11,S_12,S_22) in R^3`.  Let

\[
 r(p,n)=\dim\operatorname{aff}\{A_q(p):q\in\Gamma_n\}\le3.
\]

The minimizing matrix `S=sum alpha_q A_q` lies in this convex hull.
Caratheodory's theorem in its affine-hull form represents that same `S` using
at most `r(p,n)+1<=4` count vectors.  Because the objective depends only on
`S`, replacing `alpha` by this representation preserves optimality and (CD).
The exact dimension is therefore `r(p,n)`, obtained by the rank of the
three-coordinate difference vectors; the uniform ambient dimension is three.
It would be incorrect to assert a universal three-vector bound merely because
the underlying probability simplex is two-dimensional: `q -> (q-p)(q-p)^T`
is quadratic, and its image can have affine dimension three.

## Singular masses and collinear limits

- If exactly two masses are positive, the third support point is absent and
  cannot be selected.  Delete that category.  The active-face covariance is a
  positive scalar, the count grid is the denominator-`n` grid on that edge,
  and the same one-dimensional proof gives (1)--(2), now with Caratheodory
  support at most two.
- If only one mass is positive, `V_P=0`; the normalized object is excluded and
  the unnormalized selection error is zero.
- Keeping a zero-mass category while allowing its count vectors would change
  the support-selection problem.  In addition, the set
  `{G>=0:tr(GM)=1}` is unbounded when `M` is singular.  Hence the literal
  unreduced singular formula in the prompt has neither the correct selectable
  set nor the compactness used above.  Active-face reduction is mandatory.
- Collinearity of the original planar atoms changes the geometry matrix `G`,
  not the categorical mass covariance `M`.  Rank-one `G` is explicitly
  included in (P); it also arises as a limit of positive-definite geometries.

## Scope

This theorem is valid for every `n` and strictly clarifies the K1 proof
object.  It does not prove (CD) at the sharp constant and, by itself, is
routine finite-dimensional convex duality rather than the nonstandard
all-budget rounding mechanism.
