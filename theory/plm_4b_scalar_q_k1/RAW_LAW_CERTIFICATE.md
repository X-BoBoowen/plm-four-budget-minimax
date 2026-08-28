# Root-\(n\) Scalar Raw-Law Certificate

Phase: PLM-4B-SCALAR-Q-K1

Status: PROOF-ASSET CORRECTION — NOT A MANUSCRIPT EDIT

## Claim adjudicated

Fix

\[
\rho=(B_0,v_-,v_+,c_{\rm rad}),\qquad
B_0\ge 3,\quad 0<v_-\le v_+,\quad v_-<B_0^2,\quad c_{\rm rad}>0,
\]

and put \(v_0=v_-\). Define

\[
d_\rho^\star=
\min\!\left\{3,\frac{B_0}{16},
\frac{B_0}{16\sqrt{v_0}}\right\}>0,
\qquad
\delta_n=\frac{d_\rho^\star}{\sqrt n}.
\]

For every integer \(n\ge1\) and \(\omega\in\{-1,+1\}\), let \(X=x_0\) almost surely, \(T=\pm\sqrt{v_0}\) equiprobably, \(\theta_\omega=\beta_\omega=\omega\delta_n\), and

\[
\Pr_\omega(R=r\mid T=t)
=\frac12+\frac{r\theta_\omega t}{B_0},
\qquad Y=\frac{B_0}{2}R.
\]

Take \(\pi_0=\mu_0=0\), \(u=T\), and \(\varepsilon=Y-\theta_\omega T\). This raw law, without target clipping, satisfies the thirty obligations below. Its expected-\(L_1\) two-point lower is

\[
c_{q,\rho}^\star n^{-1/2},
\qquad
c_{q,\rho}^\star=\frac{3d_\rho^\star}{8}>0.
\]

The exponent and native information model are unchanged; only the fixed-\(\rho\) constant is capped.

## Master inequalities

The three cap inequalities give, for every \(n\ge1\),

\[
|\theta_\omega|\le3,
\qquad
\frac{|\theta_\omega|\sqrt{v_0}}{B_0}
\le\frac1{16\sqrt n}\le\frac1{16},
\qquad
|\theta_\omega|\le\frac{B_0}{16\sqrt n}\le\frac{B_0}{16}.
\]

The last display is a simultaneous consequence of the inherited \(B_0/16\) cap. The response-probability, likelihood, and outcome-residual bounds use the variance-adjusted cap; target membership uses the new cap \(3\). These are logically separate obligations.

## Thirty-field certificate

| # | Field | Exact certificate | Verdict |
|---:|---|---|---|
| 1 | Covariate law | \(X=x_0\) almost surely under both labels. | PASS |
| 2 | Public outcome class | \(\mathcal G_\mu=\{0\}\), with the constant-zero countable representation. | PASS |
| 3 | Public propensity class | \(\mathcal G_\pi=\{0\}\), with the constant-zero countable representation. | PASS |
| 4 | Nuisance truths | \(\mu_0=\pi_0=0\), so both approximation errors are exactly zero. | PASS |
| 5 | Treatment law | \(T=\pm\sqrt{v_0}\) with mass \(1/2\) each. | PASS |
| 6 | Outcome law | \(R\in\{\pm1\}\) has the displayed conditional mass and \(Y=(B_0/2)R\). | PASS |
| 7 | \(\beta_\omega\) | \(\beta_\omega=\omega d_\rho^\star/\sqrt n\). | PASS |
| 8 | Target separation | \(|\beta_+-\beta_-|=2d_\rho^\star/\sqrt n\). | PASS |
| 9 | Treatment mean | \(\mathbb E[T\mid X]=0\), hence \(\mathbb E[u\mid X]=0\). | PASS |
| 10 | Exact residual variance | \(u^2=v_0\) almost surely, so \(\mathbb E[u^2\mid X]=v_0=v_-\in[v_-,v_+]\). | PASS |
| 11 | Conditional centering | \(\mathbb E[R\mid T=t]=2\theta_\omega t/B_0\), hence \(\mathbb E[Y\mid X,T]=\theta_\omega T\). | PASS |
| 12 | Response-residual centering | \(\mathbb E[\varepsilon\mid X,T]=\mathbb E[Y-\theta_\omega T\mid X,T]=0\). | PASS |
| 13 | Treatment envelope | \(|T|=|u|=\sqrt{v_0}<B_0\) by the strict interior assumption. | PASS |
| 14 | Response envelope | \(|Y|=B_0/2\le B_0\). | PASS |
| 15 | Nuisance envelope | \(|\mu_0|=|\pi_0|=0\le B_0\). | PASS |
| 16 | Residual envelope | \(|\varepsilon|\le B_0/2+|\theta_\omega|\sqrt{v_0}\le9B_0/16<B_0\). | PASS |
| 17 | Target range | \(|\beta_\omega|\le d_\rho^\star\le3\); also \(3\le B_0\). Equality \(|\beta|=3\) at \(n=1\) is legal. | PASS |
| 18 | Atom probabilities | Conditional masses lie in \([7/16,9/16]\); the four unconditional \((t,r)\) masses lie in \([7/32,9/32]\). | PASS |
| 19 | Likelihood ratio | For uniform \(Q(t,r)=1/4\), \(dP_{\pm\delta_n}/dQ=1\pm h\), \(h=2r\delta_nt/B_0\), \(\mathbb E_Qh=0\). | PASS |
| 20 | One-sample chi-square | \(K_q=\mathbb E_Qh^2=4(d_\rho^\star)^2v_0/(nB_0^2)\le1/(64n)\). | PASS |
| 21 | \(2n\)-sample distance | \(\chi^2(P_\omega^{2n},Q^{2n})=(1+K_q)^{2n}-1<1/31<1/16\); each label has TV \(<3/32\), so cross-label TV \(<3/16<1/4\). | PASS |
| 22 | Expected-\(L_1\) Le Cam constant | With separation \(2d_\rho^\star/\sqrt n\) and cross TV \(<1/4\), risk is at least \(3d_\rho^\star/(8\sqrt n)\). | PASS |
| 23 | M1 representation | Each public class is a one-element represented class and the public pair is fixed before the label. | PASS |
| 24 | Localized complexity | The difference classes are \(\{0\}\); their localized Rademacher complexities equal zero at every positive radius. | PASS |
| 25 | \(n=1\) | All master inequalities are strongest at \(n=1\); the cap directly covers that endpoint. | PASS |
| 26 | \(v_-\downarrow0\) | \(d_\rho^\star\to\min\{3,B_0/16\}>0\) for fixed \(B_0\). No positive endpoint is included at \(v_-=0\). | PASS |
| 27 | \(v_-\uparrow B_0^2\) from inside | \(B_0/(16\sqrt{v_-})\to1/16\), so \(d_\rho^\star\to1/16>0\). This is a strict-interior limit, not a saturation theorem. | PASS |
| 28 | \(B_0=3\) | \(d_\rho^\star=\min\{3,3/16,3/(16\sqrt{v_-})\}>0\) for every \(0<v_-<9\). | PASS |
| 29 | Large \(B_0\) | For fixed \(v_-\), the cap eventually equals \(3\); if \(\sqrt{v_-}=\alpha B_0\), \(0<\alpha<1\), it is at most \(1/(16\alpha)\). Both regimes remain positive and legal. | PASS |
| 30 | Final \(c_{q,\rho}\) | \(c_{q,\rho}^\star=3d_\rho^\star/8>0\), depends only on fixed \(B_0,v_-\subset\rho\), and is independent of \(n,a,s,b,t,\Gamma,P\). | PASS |

## Why the old witness failed and this one does not

For \(B_0=64\), \(v_0=1\), \(n=1\), the old definition gives

\[
d_\rho=\min\{64/16,64/16\}=4,
\qquad |\theta_\omega|=4>3.
\]

All probability and distance inequalities may still hold, but the law is outside the target space before testing begins. Under the revised definition, \(d_\rho^\star=\min\{3,4,4\}=3\), so \(|\theta_\omega|=3\). Target clipping of an estimator plays no role in either conclusion.

## Scope

This certificate repairs only S-002/RN-001 in the proof assets. It neither edits the theorem nor resolves the separate zero-radius presentation issue, M-002, M-003, M-004, measurability/triangular-array presentation, or novelty/significance.
