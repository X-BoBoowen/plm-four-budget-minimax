# Countable joint-class localization certificate

## 1. Probability space and represented core

Fix a legal theorem tuple \(\Gamma\) and \(P\in\mathcal P(\Gamma)\). Work under
the one-observation law of \(Z=(X,T,Y)\), with
\[
  T=\pi_0(X)+u,\qquad E(u\mid X)=0,\qquad E(u^2)=v\ge v_-.
\]
Let \(\Delta\mathcal G_\mu^{\rm rep}\) be the supplied countable represented
difference core. Define
\[
 \mathcal J_\mu
 =\{\gamma T+f(X):
   \gamma\in\mathbb Q\cap[-6,6],\
   f\in\Delta\mathcal G_\mu^{\rm rep}\}.
\]
It is countable and contains zero. The interval is not an assumption:
the fitted coefficient and every rational comparator both lie in
\([-3,3]\), hence their difference lies in \([-6,6]\).

If the theorem's true \(\beta_0\) is irrational, choose a deterministic rational
\(\beta^\circ\in[-3,3]\) and a represented \(g_\mu^\circ\) within arbitrary
positive comparison slack. The empirical basic inequality is first proved for
\(\widehat\beta_0-\beta^\circ\in\mathbb Q\); only after a uniform inequality is
obtained is the deterministic slack sent to zero. Thus no irrational fitted
index is inserted into a countable supremum.

Under the frozen envelopes, \(|T|\le B_0\) and every represented difference
satisfies \(|f|\le2B_0\). Therefore every \(j\in\mathcal J_\mu\) obeys
\[
  |j|\le 6B_0+2B_0=8B_0.
\]

## 2. Exact geometry and cancellation audit

For \(j=\gamma T+f(X)\), conditional centering gives the identity
\[
 \|j\|_2^2
 =v\gamma^2+\|\gamma\pi_0+f\|_2^2.                 \tag{J.1}
\]
Consequently, on the local ball \(\|j\|_2\le R\),
\[
 |\gamma|\le R/\sqrt{v_-},\qquad
 \|f\|_2
 \le \|\gamma\pi_0+f\|_2+B_0|\gamma|
 \le C_\rho R.                                    \tag{J.2}
\]
This directly addresses the dangerous cancellation \(f\approx-\gamma\pi_0\):
it can erase the conditional-mean component but cannot erase
\(v\gamma^2\). Combining the same inequalities yields
\[
 \|j\|_2^2\ge
 \frac{v_-}{2(1+B_0)^2}
       \{\gamma^2+\|f\|_2^2\}.                     \tag{J.3}
\]

## 3. Local Rademacher calculation

Let \(\epsilon_i\) be iid Rademacher signs. For
\(R\ge r_{0,\mu}=C_\rho(s\vee h_n)\), enlarge the fixed constant so that
\(C_\rho R\ge s\). Thus the radius in (J.2) lies in the public assumption's
declared range (all radii at least \(s\)). The triangle inequality and that
frozen outcome-class budget give
\[
\begin{aligned}
 \mathfrak R_{n,P}(R;\mathcal J_\mu)
 &\le {R\over\sqrt{v_-}}\,
    E\left|{1\over n}\sum_{i=1}^n\epsilon_iT_i\right|
   +\mathfrak R_{n,P_X}(C_\rho R;
                 \Delta\mathcal G_\mu^{\rm rep})\\
 &\le C_\rho {R\over\sqrt n}
       +C_\rho c_{\rm rad}sR\\
 &\le C_\rho(1+c_{\rm rad})(s\vee h_n)R.           \tag{J.4}
\end{aligned}
\]
The scalar inequality uses
\[
 E_\epsilon\left|n^{-1}\sum_i\epsilon_iT_i\right|
 \le \{P_nT^2/n\}^{1/2}
\]
and expectation over the data, with \(E T^2\le B_0^2\).

Because the accepted theorem field has fixed \(c_{\rm rad}>0\), choose
\[
 r_{0,\mu}=C_\rho(s\vee h_n)
\]
with the fixed constant enlarged so that the right side of (J.4) is at most
\(c_{\rm rad}r_{0,\mu}R\). This constant may depend on the frozen
\(\rho=(B_0,v_-,v_+,c_{\rm rad},\ldots)\), exactly as all theorem constants do;
it is independent of \(n,a,s,b,t,\Gamma,P\).

The displayed argument holds for every \(R\ge r_{0,\mu}\). When \(s=0\),
\(r_{0,\mu}=C_\rho h_n>0\), so the proof never invokes
a literal zero-radius stochastic bound. No new joint-class assumption is used.

## 4. Lemma-field conclusion

\(\mathcal J_\mu\) is countable, contains zero, has envelope \(8B_0\), and
satisfies the exact all-radius hypothesis required by Appendix B's localized
multiplier/square-process lemma. Taking the lemma's generic observation to be
\(Z=(X,T)\) and the multiplier to be the conditionally centered outcome noise
is legitimate. For every fixed \(1\le z\le c_\rho n\), the resulting event is
uniform over \(\mathcal J_\mu\) and yields
\[
\begin{aligned}
 |(P_n-P)(\varepsilon j)|
   &\le C_\rho\{\delta_z\|j\|_2+\delta_z^2\},\\
 |(P_n-P)j^2|
   &\le C_\rho\{\delta_z\|j\|_2+\delta_z^2\},
\end{aligned}                                      \tag{J.5}
\]
where \(\delta_z=C_\rho(s\vee h_n)+\sqrt{z/n}\).

This closes the logical transfer missing from the original invocation; it does
not assert that an arbitrary added coordinate would inherit the public-class
complexity.
