# Target and Envelope Audit

## Independent inequality chain

Let

\[
\eta_n:=\frac{|\theta_\omega|\sqrt{v_0}}{B_0}.
\]

The variance-adjusted branch of the cap gives \(\eta_n\le1/(16\sqrt n)\). Therefore:

1. the conditional sign masses \(1/2\pm\eta_n\) lie in \([7/16,9/16]\);
2. \(|\theta_\omega T|\le B_0/16\);
3. \(|\varepsilon|\le B_0/2+B_0/16=9B_0/16\);
4. the likelihood perturbation satisfies \(|h|=2\eta_n\le1/(8\sqrt n)\).

The target cap is an independent chain:

\[
|\beta_\omega|=\frac{d_\rho^\star}{\sqrt n}
\le d_\rho^\star\le3.
\]

Thus probability validity cannot be substituted for target membership, and estimator clipping cannot be substituted for either.

## PLM identity and envelopes

The raw identities are

\[
T=0+u,\quad u=T,
\qquad
Y=\theta_\omega T+0+\varepsilon,
\quad \varepsilon=Y-\theta_\omega T.
\]

Since \(T\) is symmetric, \(\mathbb E[u\mid X]=0\) and \(\mathbb E[u^2\mid X]=v_0\). Since

\[
\mathbb E[R\mid T=t]
=(1)\left(\frac12+\frac{\theta_\omega t}{B_0}\right)
-(1)\left(\frac12-\frac{\theta_\omega t}{B_0}\right)
=\frac{2\theta_\omega t}{B_0},
\]

one has \(\mathbb E[Y\mid X,T]=\theta_\omega T\) and \(\mathbb E[\varepsilon\mid X,T]=0\).

The full bound list is

\[
|T|=|u|=\sqrt{v_0}<B_0,\quad
|Y|=B_0/2,\quad
|\beta_\omega|\le3\le B_0,\quad
|\mu_0|=|\pi_0|=0,\quad
|\varepsilon|\le9B_0/16.
\]

No envelope is inferred from a clipped estimate.

## Equality and limiting cases

- **Target equality:** \(B_0=64,v_0=1,n=1\) gives \(d_\rho^\star=3\) and \(\beta_\omega=\pm3\), which is inside the closed target interval.
- **Atom-bound equality:** if \(d_\rho^\star=B_0/(16\sqrt{v_0})\) and \(n=1\), then \(\eta_1=1/16\); conditional masses are exactly \(7/16\) and \(9/16\), both positive.
- **Response envelope:** \(Y\) uses only half the allowed magnitude. The residual certificate uses at most \(9/16\) of the allowed magnitude. Treatment equality is excluded in the interior because \(v_0<B_0^2\).
- **Small variance:** as \(v_0\downarrow0\), the probability constraint becomes easier; the target/inherited cap remains positive.
- **Near saturation:** as \(v_0\uparrow B_0^2\) strictly, the variance cap approaches \(1/16\), and the residual inequalities remain uniform. K1 does not continue the interior theorem to equality.

Verdict: all target and envelope obligations pass on the full frozen interior \(\rho\) domain.
