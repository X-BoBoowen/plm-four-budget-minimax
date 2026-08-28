# Independent O Oracle Proof

Status: `COMPLETE UNDER FROZEN M1`.

Assume the O-safe cell. Let `g_mu` be an M1 near-best element and
`w=u/v`. Exact normalization gives

\[
\widehat\beta_O-\beta_0
=P_n(\epsilon\widehat a)
+P_n\{(\mu_0-g_\mu)\widehat a\}
+P_n\{(g_\mu-\widehat\mu)\widehat a\}.
\tag{1}
\]

## Centered terms

Conditional on `D2,X_1:n,T_1:n`, `hat_a` is independent of first-half
outcome noise. Frozen Hoeffding/Bernstein therefore gives

\[
|P_n\epsilon(\widehat a-w)|
\le K_{noise}\|\widehat a-w\|_n\sqrt{z/n}+K_{noise}z/n.
\tag{2}
\]

The influence term `P_n epsilon w` has expected absolute value at most
`K_noise q`. Since `E[u|X]=0`, the comparator approximation term
`P_n(mu0-g_mu)w` has the same bound. Cauchy--Schwarz controls the difference
part by

\[
K_{noise}(a+\sqrt{z/n})\|\widehat a-w\|_n.
\tag{3}
\]

## Calibrated term

Apply the O calibration lemma with `f=g_mu-hat_mu`:

\[
|P_n\{(g_\mu-\widehat\mu)\widehat a\}|
\le P_n(g_\mu-\widehat\mu)^2
+K_{cal}\{\bar s^2+\lambda_Od_\pi^2+z/n+\tau_n\}.
\tag{4}
\]

The initial-fit lemma bounds the empirical square by
`K_rate(x^2+q)`.

## Rate absorption

The objective-distance lemma, (2)--(4), and C14--C15 give

\[
|\widehat\beta_O-\beta_0-P_n(\epsilon u/v)|
\le K_{rate}\{a d_\pi+x^2+\bar s^2
+(a+d_\pi)\sqrt{z/n}+z/n+q\}.
\tag{5}
\]

Because `d_pi<=K_d(y+bar_s+rho_n)` and `x<=y`,

\[
a d_\pi\le K_d\{ay+a\bar s+a\rho_n\}
\le 4K_d\{ay+x^2+q\}.
\]

The last step separates `h_n<=y` and `y<h_n`, exactly as in the R2 HCS
bridge. Also `bar_s^2<=C_rad^2(s^2+2q)<=C_rad^2(x^2+2q)`.
Thus every deterministic term in (5) is bounded by
`K_rate(q+T_mu)`.

For `1<=z<=n`, the remaining tail is
`K_rate[(a+d_pi)sqrt(z/n)+z/n]`; integrating it and adding (1)'s fixed event
failure gives

\[
E|\widehat\beta_O-\beta_0|
\le K_{exp}\{q+T_\mu\}.
\tag{6}
\]

Clipping can only decrease absolute loss because `beta0 in [-3,3]`.
Equations (1)--(6) use no statement or proof step from TAME Theorem 3.1.

