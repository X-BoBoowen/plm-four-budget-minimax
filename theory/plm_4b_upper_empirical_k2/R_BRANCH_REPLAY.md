# Independent R-branch replay

This certificate does not invoke symmetry with O. The R edit has a different
objective, two empirical measures, a different fitted object, and a random
denominator; each is audited directly.

Fix \(P\) and \(1\le z\le c_\rho n\). Write
\[
 m_0(X)=E(Y\mid X)=\beta_0\pi_0(X)+\mu_0(X),\quad
 r=\bar t,\quad d=d_{\rm all},\quad
 w_z=\sqrt{z/n},
\]
\[
 \lambda=\lambda_R=K_\lambda(r/d)^2,\qquad
 \ell=\sqrt{\tau_n/\lambda},\qquad
 \delta_z=C_\rho(r+w_z).
\]
On the R-safe cell \(y<x\), the construction gives \(r>0\),
\(d\ge K_dr\), \(\lambda\le1/16\), \(d\le6B_0\), and
\(d\le C_\rho(x+y+r+\rho_n)\).

## 1. Two-sample calibration objective

For \(f\in\Delta\mathcal G_\pi\), define
\[
 H_\pi(m)=
 \sup_f\{|P_2(Yf)-P_1(mf)|-P_1f^2\}.
\]
Let \(\xi=Y-m_0(X)\). The two independent samples and the public treatment
difference-class process give, uniformly in represented \(f\),
\[
\begin{aligned}
 |P_2(\xi f)|&+|(P_2-P)(m_0f)|+|(P_1-P)(m_0f)|\\
 &\quad+|(P_1-P)f^2|
 \le C_\rho\{\delta_z\|f\|_2+\delta_z^2\}.          \tag{R.1}
\end{aligned}
\]
Insertion of \(m_0(X_{1:n})\) and exact maximization of the resulting
quadratic prove
\[
 H_\pi(m_0(X_{1:n}))\le C_\rho\delta_z^2.           \tag{R.2}
\]

The initial-fit bounds, including corrected (B.9*), imply
\[
 \|\widetilde m-m_0\|_{2,n}\le C_\rho(d+\delta_z).
                                                               \tag{R.3}
\]
Comparing the approximate objective at \(\widehat m\) and
\(m_0(X_{1:n})\) gives independently
\[
\begin{aligned}
 H_\pi(\widehat m)
 &\le C_\rho\{\delta_z^2+\lambda(d+\delta_z)^2+\tau_n\},\\
 \|\widehat m-m_0\|_{2,n}
 &\le C_\rho\{d+\delta_z+\delta_z/\sqrt\lambda+\ell\}\\
 &\le C_\rho\{d+r+w_z+(d/r)w_z+\ell\}.              \tag{R.4}
\end{aligned}
\]

For every represented \(f\), the exact identity
\[
\begin{aligned}
 P_1\{(m_0-\widehat m)f\}
 ={}&[P_2(Yf)-P_1(\widehat mf)]\\
 &-[P_2(Yf)-P_1(m_0f)]
\end{aligned}
\]
and (R.1)--(R.4) yield the uniform calibration
\[
 |P_1\{(m_0-\widehat m)f\}|
 \le C_\rho\{\|f\|_2^2+\delta_z^2
       +\lambda(d+\delta_z)^2+\tau_n\}.             \tag{R.5}
\]
Uniformity precedes substitution of
\(f=\widehat\pi-g_\pi\).

## 2. Denominator

With \(e_\pi=\widehat\pi-\pi_0\),
\[
 D=P_1(T-\widehat\pi)^2=P_1(u-e_\pi)^2.
\]
Condition on \(\mathcal F_2=\sigma(\mathcal D_2)\), so \(e_\pi\) is a fixed
function of \(X\) for the D1 empirical process. Exact expansion gives
\[
 D=v+\|e_\pi\|_2^2+(P_1-P)u^2
     -2P_1(ue_\pi)+(P_1-P)e_\pi^2.                 \tag{R.6}
\]
Split \(e_\pi=(\widehat\pi-g_\pi)+(g_\pi-\pi_0)\) before applying the
process event: the first part is a represented public difference and the
second is a fixed proof comparator. Bernstein, the uniform treatment
difference-class process, and fixed-comparator concentration then bound the
last three terms by \(C_\rho(w_z+w_z^2)\). Reducing only the already permitted
fixed endpoint \(c_\rho\) yields
\[
 v_-/2\le D\le C_\rho,\qquad 1\le z\le c_\rho n.   \tag{R.7}
\]
Thus the estimator's floor is inactive on the good event and remains its
legal definition off that event.

## 3. Exact R identity and term bounds

Put \(r_m=\widehat m-m_0\). Direct substitution, with no O-branch object,
gives
\[
\begin{aligned}
 D(\widehat\beta_R^{\rm raw}-\beta_0)
={}&P_1\{\varepsilon(u-e_\pi)\}
   -P_1\{r_m(u-e_\pi)\}\\
 &+\beta_0\{P_1(ue_\pi)-P_1e_\pi^2\}.              \tag{R.8}
\end{aligned}
\]
For a deterministic represented near-best \(g_\pi\),
\[
 \|e_\pi\|_{2,n}\le C_\rho(y+r+w_z),\qquad
 \|g_\pi-\pi_0\|_{2,n}\le C_\rho(b+w_z).            \tag{R.9}
\]
The correct sigma-fields and (R.5) then give
\[
\begin{array}{ll}
\text{(i)}&
 |P_1\{\varepsilon(u-e_\pi)\}|
 \le C_\rho(1+y+r+w_z)w_z,\\[1mm]
\text{(ii)}&
 |P_1(r_mu)|
 \le C_\rho\{d+r+w_z+(d/r)w_z+\ell\}w_z,\\[1mm]
\text{(iii)}&
 |P_1(r_me_\pi)|\\
 &\quad\le C_\rho\big[
  (y+r+w_z)^2+(r+w_z)^2+\lambda(d+r+w_z)^2+\tau_n\\
 &\hspace{32mm}
 +(b+w_z)\{d+r+w_z+(d/r)w_z+\ell\}\big],\\[1mm]
\text{(iv)}&
 |P_1(ue_\pi)|+P_1e_\pi^2\\
 &\quad\le C_\rho\{(y+r+w_z)w_z+(y+r+w_z)^2\}.
\end{array}                                        \tag{R.10}
\]
Term (i) uses outcome centering given \(\mathcal F_T\); term (ii) uses
\(E(u\mid X)=0\) given \(\mathcal F_X\); term (iii) splits
\(e_\pi=(\widehat\pi-g_\pi)+(g_\pi-\pi_0)\), applies (R.5) to the first
part, and empirical Cauchy--Schwarz to the second.

Divide by (R.7) and use clipping. Exact expansion gives
\[
\begin{aligned}
 |\widehat\beta_R-\beta_0|
 \le C_\rho\bigg[&
 bd+y^2+r^2+\lambda d^2+\tau_n+\ell(b+r)\\
 &+(1+b+d+y+r)w_z+{bd\over r}w_z
 +\left(1+{d\over r}\right)w_z^2
 +w_z^3+\ell w_z\bigg].                            \tag{R.11}
\end{aligned}
\]
The \((bd/r)w_z\) and \((d/r)w_z^2\) terms are genuine consequences of
(R.4), not decorative padding.

## 4. R-safe continuous absorption

Let \(q=n^{-1/2}\), \(x=a+s\), \(y=b+t\), with \(y<x\). The frozen
relations give
\[
 r\asymp_\rho t\vee h_n,\quad
 r^2\le C_\rho(y^2+q),\quad
 d\le C_\rho(x+y+r+\rho_n),\quad
 \lambda d^2=C_\rho r^2.                            \tag{R.12}
\]
Then
\[
 bd\le C_\rho(bx+y^2+q).                            \tag{R.13}
\]
Indeed \(by\le y^2\), \(bt\le y^2\), and for \(bh_n\):
if \(h_n\le x\), use \(bh_n\le bx\); if \(x<h_n\), then
\(b\le y<x<h_n\) and \(bh_n\le h_n^2\le2q\).

Since \(q/r\le C_\rho\),
\[
 {bd\over r}q\le C_\rho(bx+y^2+q).                 \tag{R.14}
\]
Using \(d\le6B_0\),
\[
 {d\over r}q^2
 \le {6B_0\over C_\rho\sqrt{n\log(en)}}
 \le C_\rho q.                                     \tag{R.15}
\]
The \(\ell\) terms obey the same bounds because
\(\ell=C_\rho\rho_nd/r\). Every coefficient of \(w_z\) is uniformly
bounded. Therefore the expectation-scale version of every term in (R.11)
is absorbed by
\[
 C_\rho(q+bx+y^2).                                  \tag{R.16}
\]

## 5. Independence from O

The only inherited results are the general public-class process lemma and
the now-certified initial-fit bounds. R does not use \(a_0\), \(\widehat a\),
\(H_\mu\), O normalization, or O's five-term identity. This meets the frozen
no-mirror obligation.
