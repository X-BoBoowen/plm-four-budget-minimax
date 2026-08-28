# Target-Separation Certificate

Status: `EXACT`.

## PLM-preserving identity

For binary `T,Y`, direct expansion gives

\[
4p(t,y\mid x)
=1+t\pi(x)+y\{\mu(x)+\beta\pi(x)\}
+ty\{\beta+\pi(x)\mu(x)\}.
\]

The frozen construction sets

\[
\pi=\sigma\gamma\phi_j,qquad
\mu_0=\sigma\rho\phi_j,qquad
\mu_1=0,qquad
\beta_0=0,qquad
\beta_1=\Delta=\gamma\rho.
\]

Because `phi_j^2=1`,

\[
\beta_0+\pi\mu_0=\gamma\rho=\Delta
=\beta_1+\pi\mu_1.
\]

Thus the target shift is paid for by the same latent coefficient product that matches the conditional `TY` moment. No second perturbation is used.

## Componentwise separation

Every null has target `0`; every alternative has target `Delta`. Hence

\[
\inf_{P\in\operatorname{supp}(\Pi_1)}
|\theta(P)-0|=\frac1{64}\rho^2.
\]

For the Core sequence, this is `n^-1/8/64`, whereas the old lower face is of order `rho^3=n^-3/16`; their ratio is `rho^-1/64` and diverges.

## Moment-falsifier result

The immediately dangerous moment `E[TY|X]` is exactly matched, not approximately matched. After sign mixing, the one-sample conditional means of `T` and `Y` also vanish. Therefore no one-observation first moment separates the mixture labels. The remaining repeated-sample dependence is handled, rather than assumed away, by the exact chi-square calculation.
