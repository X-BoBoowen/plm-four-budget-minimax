# Le Cam and Minimax-Quantifier Proof

## Threshold reduction for expected absolute loss

Fix an arbitrary measurable estimator `hat beta` with the full public-class and budget access allowed by the source. Define

\[
\psi=\mathbf1\{\widehat\beta\ge\Delta/2\}.
\]

Under every null component the target is zero, so `psi=1` implies `|hat beta|>=Delta/2`. Under every alternative component the target is `Delta`, so `psi=0` implies `|hat beta-Delta|>=Delta/2`. Averaging first within each fuzzy mixture and then across the two labels gives

\[
\frac12E_{M_0^N}|\widehat\beta|
+\frac12E_{M_1^N}|\widehat\beta-\Delta|
\ge\frac\Delta4
\{M_0^N(\psi=1)+M_1^N(\psi=0)\}.
\]

For any test, the error sum is at least `1-TV(M_0^N,M_1^N)`. Once the certified TV bound is at most `1/2`,

\[
\frac12E_{M_0^N}|\widehat\beta|
+\frac12E_{M_1^N}|\widehat\beta-\Delta|
\ge\frac\Delta8
=\frac{\rho^2}{512}.
\]

This is a direct `L1` argument; it does not pass through squared risk or Jensen's inequality.

## Mixture-to-component supremum

Both priors are supported on the same public class pair. Writing their component weights explicitly, the left side above is

\[
\frac1{4p}\sum_{j,\sigma}
\left[
E_{P_{0,j,\sigma}^{\otimes N}}|\widehat\beta|
+E_{P_{1,j,\sigma}^{\otimes N}}|\widehat\beta-\Delta|
\right].
\]

Every summand distribution belongs to the same `P(F_mu,F_pi)`. Therefore

\[
\sup_{P\in\mathcal P(F_\mu,F_\pi)}
E_{P^{\otimes N}}|\widehat\beta-\beta(P)|
\]

dominates that finite average for every estimator, including estimators that exhaustively search the public classes.

## Infimum and outer supremum directions

The preceding lower bound holds pointwise for every measurable estimator supplied with the chosen public classes. Taking the infimum cannot reduce it below `rho^2/512`. The source minimax risk then takes a supremum over all admissible class pairs; since the frozen pair is admissible, that supremum is at least the risk of this pair. In symbols,

\[
\begin{aligned}
m(n,(\rho,0),(0,\rho))
&=\sup_{\text{admissible }(F_\mu,F_\pi)}
\inf_{\widehat\beta}\sup_{P\in\mathcal P(F_\mu,F_\pi)}R_P(\widehat\beta)\\
&\ge
\inf_{\widehat\beta}\sup_{P\in\mathcal P(F_\mu^{\rm fr},F_\pi^{\rm fr})}R_P(\widehat\beta)\\
&\ge\rho^2/512.
\end{aligned}
\]

The proof uses neither a computational restriction nor ignorance of the public class descriptions. The only hidden variables are the ordinary adversarial distribution/component choices inside the source's innermost supremum.

## Verdict

For every `n>=4^16`, all legality and TV conditions used above hold. The frozen expected-absolute-risk lower bound follows with the advertised constant.
