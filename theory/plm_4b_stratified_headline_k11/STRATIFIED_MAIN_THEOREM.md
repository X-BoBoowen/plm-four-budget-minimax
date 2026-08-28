# PLM-4B stratified headline theorem

Status: **assembled project theorem; not yet a manuscript claim**.

Let the authoritative Q1/M1 paired minimax risk be
\[
R^{\mathrm{pair}}_{n,\rho}(a,s,b,t)
=\sup_{\Gamma\in\mathfrak G_\rho(a,s,b,t)}
  \inf_{\delta_\Gamma\ \mathrm{Borel}}
  \sup_{P\in\mathcal P(\Gamma)}
  \mathbb E_P|\delta_\Gamma(Z_1,\ldots,Z_{2n})-\beta(P)|,
\]
under the authoritative nonempty-public-pair convention. Put
\[
q=n^{-1/2},\quad A=a+s^2,\quad B=b+t^2,
\quad M=(s\wedge t)^2,
\]
\[
O=t(a\wedge t),\quad P=s(b\wedge s),\quad X=AB+M+O+P,
\]
and fix \(\rho=(B_0,v_-,v_+,c_{\rm rad})\), with \(B_0\ge3\).

## Theorem (E/I/S stratification)

1. **E — empty:** If \(v_->B_0^2\), no law satisfies the bounded treatment-residual and conditional-variance requirements. The minimax rate is therefore not assigned on this empty experiment class.

2. **I — strict interior:** If \(0<v_-<B_0^2\) and \(v_+\ge v_-\), then there are constants
   \(0<c_\rho\le C_\rho<\infty\), depending only on the fixed tuple \(\rho\), such that, for every integer \(n\ge1\) and every \((a,s,b,t)\in[0,1]^4\),
   \[
   c_\rho(q+X)\le R^{\mathrm{pair}}_{n,\rho}(a,s,b,t)
   \le C_\rho(q+X).
   \]
   An explicit admissible lower constant is
   \[
   c_\rho=\frac1{10}\min\{c_{q,\rho},c_{P,\rho},c_{O,\rho},c_{ab,\rho},c_{M,\rho}\}.
   \]

3. **S — saturation:** If \(v_-=B_0^2\), then for every nonempty public pair, every \(n\ge1\), and every budget tuple,
   \[
   \frac{3}{128\sqrt n}\le R^{\mathrm{pair}}_{n,\rho}(a,s,b,t)
   \le\frac1{\sqrt{2n}}.
   \]
   The nuisance-interaction terms vanish because the variance and envelope jointly identify \(\pi=0\) and reduce estimation to a bounded sample mean.

The I constants are pointwise in \(\rho\), not uniform as \(v_-\uparrow B_0^2\). The S result is a separate identification regime, not a continuous extension of I. No comparison theorem is claimed false merely because it omits this enlarged-envelope boundary.

