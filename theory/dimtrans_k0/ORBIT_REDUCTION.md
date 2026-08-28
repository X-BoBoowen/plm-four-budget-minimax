# Exact count-orbit reduction

Let `k=(k_1,...,k_n,k_{n+1})` be a nonnegative integer count with total
`n`, and define

\[
 s=\sum_{i=1}^n k_i,\qquad h=\sum_{i=1}^n k_i^2,\qquad N=n^2a.
\]

For `e=k/n-p`, direct projection gives

\[
 \|P_Ae\|^2={nh-s^2\over n^3},\qquad
 \|P_Be\|^2={n+1\over n^3}(s-N)^2.
\]

Consequently the frozen dual loss is exactly

\[
 \ell_G(k)={u(nh-s^2)+v(n+1)(s-N)^2\over n^3}. \tag{1}
\]

This proves that the loss depends only on `(s,h)`.

Because `0<=s<=n` and each `k_i` is a nonnegative integer,

\[
 h-s=\sum_{i=1}^n k_i(k_i-1)\ge0.
\]

Equality holds exactly when the light counts are zero or one.  Since `u>=0`,
(1) is minimized at fixed `s` by `h=s`, realized by choosing `s` distinct
light categories once and assigning the remaining `n-s` counts to the heavy
category.  It therefore suffices, as a theorem rather than an enumeration,
to compare

\[
 L_{n,s}(a;u,v)={u s(n-s)+v(n+1)(s-n^2a)^2\over n^3},
 \qquad s=0,\ldots,n. \tag{2}
\]

The mass covariance has eigenvalue `a` on `A`, eigenvalue `(n+1)ab` on
`B`, and zero on `span{mathbf1}`.  Hence

\[
 \operatorname{tr}(GM)=u(n-1)a+v(n+1)ab. \tag{3}
\]

Equations (2)--(3) reduce the original combinatorial count problem to `n+1`
scalar inequalities and one normalization.
