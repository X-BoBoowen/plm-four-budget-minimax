# O-branch all-\(z\) reconstruction

Fix \(P\), the deterministic represented near-best \(g_\mu\), and
\(1\le z\le c_\rho n\). Write
\[
 r=\bar s,\quad d=d_\pi,\quad w_z=\sqrt{z/n},\quad
 \lambda=\lambda_O=K_\lambda(r/d)^2,\quad
 \ell=\sqrt{\tau_n/\lambda}.
\]
On the O-safe cell, the frozen construction gives \(r>0\), \(d\ge K_dr\),
\(\lambda\le1/16\), \(d\le2B_0\), and
\(d\le C_\rho(y+r+\rho_n)\).

## 1. Population benchmark with the missing fluctuation restored

Let
\[
 D_0=P_1(Tu),\qquad a_0=u/D_0,\qquad w=u/v.
\]
On the fixed-\(z\) Bernstein event, \(D_0\ge v_-/2\) and
\(P_1(Ta_0)=1\). Hence the exact normalization reduces the calibration
functional to
\[
 H_\mu(a_0)
 =\sup_{f\in\Delta\mathcal G_\mu}
    \{|P_1(fa_0)|-P_1f^2\}.                         \tag{O.1}
\]
Because \(E(fu)=0\), the localized multiplier and square bounds give, with
\(\delta=C_\rho(r+w_z)\),
\[
\begin{aligned}
 |P_1(fa_0)|
   &\le C_\rho\{\delta\|f\|_2+\delta^2\},\\
 P_1f^2
   &\ge \|f\|_2^2-C_\rho\{\delta\|f\|_2+\delta^2\}.
\end{aligned}
\]
Maximizing the resulting concave quadratic in \(\|f\|_2\) proves
\[
 H_\mu(a_0)\le C_\rho(r^2+w_z^2).                  \tag{O.2}
\]
Thus the original \(C_\rho r^2\) display is false as an all-\(z\) bound:
the \(w_z^2\) term is structurally required.

## 2. Denominator and objective comparison

Let
\[
 \widetilde D=(v/2)\vee P_1\{T(T-\widehat\pi)\},\qquad
 \widetilde a=(T-\widehat\pi)/\widetilde D.
\]
Projection is one-Lipschitz and fixes \(D_0\) on the good event. The initial
propensity bound, empirical square control, and bounded denominators give
\[
 \|\widetilde a-a_0\|_{2,n}\le C_\rho(d+w_z).       \tag{O.3}
\]

Approximate optimality of \(\widehat a\), nonnegativity of \(H_\mu\), (O.2),
and (O.3) give the raw comparison
\[
\begin{aligned}
 \lambda\|\widehat a-\widetilde a\|_{2,n}^2
   +H_\mu(\widehat a)
 &\le \lambda\|a_0-\widetilde a\|_{2,n}^2
     +H_\mu(a_0)+\tau_n\\
 &\le C_\rho\{\lambda(d+w_z)^2+r^2+w_z^2+\tau_n\}.
                                                               \tag{O.4}
\end{aligned}
\]
Taking a square root and using
\(\sqrt\lambda=\sqrt{K_\lambda}\,r/d\) yields
\[
 \|\widehat a-\widetilde a\|_{2,n}
 \le C_\rho\{d+w_z+(d/r)w_z+\ell\}.                \tag{O.5}
\]
The same comparison without division gives
\[
 H_\mu(\widehat a)
 \le C_\rho\{r^2+w_z^2+\lambda(d+w_z)^2+\tau_n\}.  \tag{O.6}
\]
Finally, \(\|a_0-w\|_{2,n}\le C_\rho w_z\), so
\[
 \|\widehat a-w\|_{2,n}
 \le C_\rho\{d+w_z+(d/r)w_z+\ell\}.                \tag{O.7}
\]
Equation (O.5) is the exact location at which the omitted
\((d/r)w_z\) appears.

## 3. Exact five-term identity

Exact empirical normalization gives
\[
\begin{aligned}
 \widehat\beta_O^{\rm raw}-\beta_0
 ={}&P_1(\varepsilon w)
 +P_1\{\varepsilon(\widehat a-w)\}\\
 &+P_1\{(\mu_0-g_\mu)w\}
 +P_1\{(\mu_0-g_\mu)(\widehat a-w)\}\\
 &+P_1\{(g_\mu-\widehat\mu)\widehat a\}.            \tag{O.8}
\end{aligned}
\]
This is exhaustive: no denominator remainder remains because
\(P_1(T\widehat a)=1\).

The corrected termwise bounds are
\[
\begin{array}{ll}
\text{(i)}&
 |P_1(\varepsilon w)|\le C_\rho w_z,\\[2mm]
\text{(ii)}&
 |P_1\{\varepsilon(\widehat a-w)\}|
 \le C_\rho\{d+w_z+(d/r)w_z+\ell\}w_z,\\[2mm]
\text{(iii)}&
 |P_1\{(\mu_0-g_\mu)w\}|
 \le C_\rho(aw_z+w_z^2),\\[2mm]
\text{(iv)}&
 |P_1\{(\mu_0-g_\mu)(\widehat a-w)\}|\\
 &\qquad\le
 C_\rho(a+w_z)\{d+w_z+(d/r)w_z+\ell\},\\[2mm]
\text{(v)}&
 |P_1\{(g_\mu-\widehat\mu)\widehat a\}|\\
 &\qquad\le
 C_\rho\{(x+r+w_z)^2+r^2+w_z^2
          +\lambda(d+w_z)^2+\tau_n\}.
\end{array}                                        \tag{O.9}
\]
For (v), first apply the uniform calibration inequality to the represented
difference \(g_\mu-\widehat\mu\), then use (B.9*) and the uniform square
process. The random fitted difference is inserted only after those events
are uniform.

## 4. Corrected source map

Expanding (O.9), using \(2uv\le u^2+v^2\), and retaining harmless
nonnegative padding gives
\[
\begin{aligned}
 |\widehat\beta_O-\beta_0|
 \le C_\rho\bigg[&
 ad+x^2+r^2+\lambda d^2+\tau_n+\ell(a+r)\\
 &+(1+a+d+x+r)w_z
 +{ad\over r}w_z
 +\left(1+{d\over r}\right)w_z^2
 +w_z^3+\ell w_z\bigg].                            \tag{O.10}
\end{aligned}
\]
Clipping cannot increase absolute loss because \(\beta_0\in[-3,3]\).

| Corrected term | Originating inequality | Absorption rule | Final envelope location |
|---|---|---|---|
| \(ad\) | term (iv) | retained, then (O.12) | first line of (O.10) |
| \(x^2,r^2\) | calibrated term (v) and corrected B.9* | \(2uv\le u^2+v^2\) | first line |
| \(\lambda d^2,\tau_n\) | objective/calibration (O.6) | retained | first line |
| \(\ell a,\ell w_z\) | terms (iv) and (ii) | retained; \(\ell r\) is nonnegative padding | first and second lines |
| coefficient times \(w_z\) | (i)--(v), including \(dw_z,aw_z,xw_z,rw_z\) | collect bounded coefficients | second line |
| \((ad/r)w_z\) | \(a\) times the norm-level term in (O.7) | retained, then (O.13) | second line |
| \((d/r)w_z^2\) | (ii) and \(w_z\) times (O.7) in (iv) | retained, then (O.13) | second line |
| \(w_z^2\) | (ii)--(v), including the repaired (O.2) | collect | second line |
| \(w_z^3\) | optional nonnegative common-envelope padding | no proof step requires it | second line |

The following requested candidates do not occur:

- no standalone \((d/r)w_z\): the norm-level term is always multiplied by
  either \(a\) or \(w_z\) in (O.8);
- no \((d/r)w_z^3\): no corrected term squares (O.7);
- no \(\lambda^{-1}w_z^2\): objective comparison is square-rooted once for
  the norm and is retained without division for calibration.

This explicitly withdraws the original proof's claim that the amplification
terms were not hiding an omitted O term. They are required by the corrected
intermediate proof, even though their final expectation is absorbable.

## 5. Continuous absorption on the O-safe cell

Let \(q=n^{-1/2}\), \(x=a+s\), and \(y=b+t\), with \(x\le y\).
The frozen deterministic relations imply
\[
 r\asymp_\rho s\vee h_n,\quad
 r^2\le C_\rho(x^2+q),\quad
 d\le C_\rho(y+r+\rho_n),\quad
 \lambda d^2=C_\rho r^2,\quad
 \rho_n\le q\le C_\rho r.                           \tag{O.11}
\]
They give
\[
 ad\le C_\rho(ay+x^2+q).                            \tag{O.12}
\]
Indeed \(as\le x^2/4\); for \(ah_n\), use \(h_n\le y\) to obtain \(ay\),
and otherwise \(a\le x\le y<h_n\) to obtain \(ah_n\le h_n^2\le2q\).

Similarly,
\[
 {ad\over r}q\le C_\rho(ay+x^2+q),\qquad
 {d\over r}q^2\le C_\rho q.                         \tag{O.13}
\]
For the first inequality use \(q/r\le C_\rho\) and
\(d\le C_\rho(y+r+\rho_n)\). For the second use
\(d\le2B_0\) and
\[
 {d\over nr}\le
 {2B_0\over C_\rho\sqrt{n\log(en)}}\le C_\rho q.
\]
All coefficients in the linear \(w_z\) term are uniformly bounded.
Finally
\[
 \ell={\rho_n\over\sqrt\lambda}
 \le C_\rho{\rho_nd\over r},
\]
and the same split as (O.13) proves
\(\ell(a+r)+\ell q\le C_\rho(q+ay+x^2)\).
Thus every expectation-scale monomial in (O.10) is absorbed by
\[
 C_\rho(q+ay+x^2)                                   \tag{O.14}
\]
without a stronger assumption or a smaller theorem field.
