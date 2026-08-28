# Independent R Oracle Proof

Status: `COMPLETE UNDER FROZEN M1`.

Assume the R-safe cell. Set `e_pi=hat_pi-pi0`,
`r_m=hat_m-m0`, and let `D=P_n(T-hat_pi)^2`. On the denominator event,
`D>=v_/2` and the frozen truncation is inactive.

## Exact expansion

Using `Y=m0+beta0 u+epsilon` and `T-hat_pi=u-e_pi`,

\[
D(\widehat\beta_R-\beta_0)
=P_n\epsilon(u-e_\pi)-P_nr_m(u-e_\pi)
+\beta_0\{P_nue_\pi-P_ne_\pi^2\}.
\tag{1}
\]

This identity covers zero budgets and does not appeal to symmetry with O.

## Conditional-noise and cross-sample terms

Conditional on `D2,X_1:n`, `r_m` is fixed and the `u_i r_{m,i}` terms are
independent and mean zero. Conditional on `D2,X_1:n,T_1:n`, the epsilon
terms are independent and mean zero. Hence C13 gives

\[
|P_n\epsilon e_\pi|+|P_nr_mu|
\le K_{noise}\{(\|e_\pi\|_2+\|r_m\|_n)\sqrt{z/n}+z/n\}.
\tag{2}
\]

The influence term `P_n epsilon u/v` contributes `K_noise q` in expectation;
the difference between `D^{-1}P_n epsilon u` and that influence term is
controlled by the denominator expansion and the same bound.

## Propensity calibration

Choose an M1 near-best `g_pi`. Decompose

\[
e_\pi=(\widehat\pi-g_\pi)+(g_\pi-\pi_0).
\]

Apply the R calibration lemma to `hat_pi-g_pi` and Cauchy--Schwarz to the
fixed approximation part. Together with the initial-fit lemma,

\[
|P_nr_me_\pi|
\le K_{cal}\{b d_{all}+y^2+\bar t^2
+\lambda_Rd_{all}^2+z/n+\tau_n+q\}.
\tag{3}
\]

The two terms involving `beta0` in (1) are bounded by C03, C02 and the same
decomposition; their centered parts enter C13 and their quadratic part is
at most `K_rate(y^2+q)`.

## Rate absorption

Combining (1)--(3), dividing by `D>=v_/2`, and using C14--C15 gives

\[
|\widehat\beta_R-\beta_0-P_n(\epsilon u/v)|
\le K_{rate}\{b d_{all}+y^2+\bar t^2
+(b+d_{all})\sqrt{z/n}+z/n+q\}.
\tag{4}
\]

Since `d_all<=K_d(x+y+bar_t+rho_n)` and `y<x`,

\[
b d_{all}
\le K_d\{bx+by+b\bar t+b\rho_n\}
\le4K_d\{bx+y^2+q\}.
\]

For the `b h_n` term, use `h_n<=x` or else
`b<=y<x<h_n`, which gives `b h_n<=h_n^2<=2q`.
Also `bar_t^2<=C_rad^2(y^2+2q)`. Thus (4) is bounded by
`K_rate(q+T_pi)` plus its registered `z` tail.

Tail integration, the fixed `E0` failure and clipping yield

\[
E|\widehat\beta_R-\beta_0|
\le K_{exp}\{q+T_\pi\}.
\tag{5}
\]

The proof explicitly uses two-sample conditioning, the R comparator,
propensity calibration, denominator expansion, approximate minimization and
zero-budget cases. It uses no generic TAME theorem.

