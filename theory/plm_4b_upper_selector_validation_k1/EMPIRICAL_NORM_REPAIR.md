# Empirical-Norm Repair

## Uniform square-process conversion

For either represented difference core, let `Delta` be `bar t+w_z` or
`bar s+w_z`. By construction of `C_rad`, the applicable localized-process
radius is at most `Delta`. The event is formed uniformly over the countable
core before a fitted index is inserted. With `K_sq` as defined in the DAG,

\[
 |(P_n-P)f^2|\le K_{\rm sq}\{\Delta\|f\|_2+\Delta^2\}
\]

simultaneously for every represented difference `f`. For
`c_sq=K_sq+sqrt(K_sq)`,

\[
 \|f\|_n^2\le \|f\|_2^2+K_{\rm sq}\Delta\|f\|_2
                   +K_{\rm sq}\Delta^2
             \le(\|f\|_2+c_{\rm sq}\Delta)^2,
\]

because `2c_sq>=K_sq` and `c_sq^2>=K_sq`. Hence

\[
 \|f\|_n\le\|f\|_2+c_{\rm sq}\Delta. \tag{E.1}
\]

The fitted differences used below are in the countable cores:
`hat pi-g_pi` is a difference of two represented propensity functions, and
`hat mu-g_mu` is a difference of two represented outcome functions. Thus the
uniform event precedes the random fitted-index substitution.

## Fixed comparator conversion

For a deterministic comparator residual `r` with `||r||_2<=R` and
`|r|<=B_pi`, one-sided bounded Bernstein gives

\[
 P_nr^2\le R^2+\sqrt2B_\pi Rw_z+\frac23B_\pi^2w_z^2
          \le(R+B_\pi w_z)^2. \tag{E.2}
\]

Thus `||r||_n<=R+B_pi w_z`. The same formula applies to outcome and
propensity comparator residuals because their truths are bounded by `B_0`
and represented candidates by `B_G`.

## Propensity empirical radius

For an `epsilon_cmp`-best represented `g_pi`, put
`h=hat pi-g_pi` and `r_pi=g_pi-pi_0`. With

\[
 S_\pi=y+\bar t+w_z+\rho_n,
\]

(B.7) and the comparator budget imply

\[
 \|h\|_2\le(K_5+1)S_\pi+\varepsilon_{\rm cmp}.
\]

Equations (E.1)--(E.2) therefore give

\[
 \|\widehat\pi-\pi_0\|_n
 \le L_\pi S_\pi+2\varepsilon_{\rm cmp},\qquad
 L_\pi=K_5+c_{\rm sq}+B_\pi+2. \tag{E.3-eps}
\]

For every positive slack the failure probability has the same
`C_rho e^{-z}` bound. Even if the population infimum is not attained, scalar
tail-event continuity yields

\[
 \Pr\{\|\widehat\pi-\pi_0\|_n>L_\pi S_\pi\}
 =\lim_{m\to\infty}
 \Pr\{\|\widehat\pi-\pi_0\|_n>L_\pi S_\pi+2/m\}
 \le C_\rho e^{-z}. \tag{E.3}
\]

This is the correct zero-slack passage. It does not assert one event shared by
an infinite sequence of comparator-specific Bernstein events.

## Joint outcome empirical radius

For the B.9 comparator `g_mu`, put `f=hat mu-g_mu` and
`r_mu=g_mu-mu_0`. With

\[
 S_\mu=x+\bar s+w_z+\rho_n,
\]

the population **sum** bound (B.9), (E.1), and (E.2) give

\[
 |\widehat\beta_0-\beta_0|+\|\widehat\mu-\mu_0\|_n
 \le L_\mu S_\mu+2\varepsilon_{\rm cmp},
\]

where

\[
 L_\mu=K_6+c_{\rm sq}+B_\pi+2.
\]

The same tail-event limit yields the exact zero-slack statement

\[
 |\widehat\beta_0-\beta_0|+\|\widehat\mu-\mu_0\|_n
 \le L_\mu S_\mu \tag{E.4}
\]

with the required failure probability. No extra copy of `K_6` is needed:
the population bound already controls the sum of the coefficient and
outcome-nuisance errors.

## O cap transfer

On `x<=y`,

\[
 \bar t\le C_{\rm rad}y+\bar s.
\]

On the event `D_0>=v_-/2`, the exact denominator algebra gives

\[
 \|\widetilde a-a_0\|_n
 \le C_u\|\widehat\pi-\pi_0\|_n,
 \qquad C_u=2/v_-+4B_0^2/v_-^2. \tag{E.5}
\]

If the O cap is inactive, `d_pi=8(y+bar s+rho_n)`, and (E.3) bounds the
deterministic part by `L_pi(1+C_rad)d_pi/8`. If it is active,
`d_pi=B_pi` and the pointwise envelope gives
`|hat pi-pi_0|<=d_pi`. Therefore, including cap equality,

\[
 \|\widetilde a-a_0\|_n\le K_8^*(d_\pi+w_z). \tag{E.6}
\]

## R cap transfer

With `tilde m=hat beta_0 hat pi+hat mu` and
`m_0=beta_0 pi_0+mu_0`,

\[
 \widetilde m-m_0=(\widehat\beta_0-\beta_0)\widehat\pi
 +\beta_0(\widehat\pi-\pi_0)+(\widehat\mu-\mu_0).
\]

Thus

\[
 \|\widetilde m-m_0\|_n
 \le B_{\mathcal G}|\widehat\beta_0-\beta_0|
      +3\|\widehat\pi-\pi_0\|_n
      +\|\widehat\mu-\mu_0\|_n.
\]

On `y<x`, `bar s<=C_rad x+bar t`. Equations (E.3)--(E.4) give

\[
 \|\widetilde m-m_0\|_n
 \le L_R(x+y+\bar t+\rho_n+w_z).
\]

If the R cap is inactive, the deterministic base is `d_all/8`; if active,
the pointwise envelope is exactly `B_all=d_all`. Hence, including equality,

\[
 \|\widetilde m-m_0\|_n\le K_m^*(d_{\rm all}+w_z). \tag{E.7}
\]

## Verdict

The population-to-empirical gap closes under the existing countable M1
interface and fixed envelopes. The consultant's conclusion survives, but its
phrase about finitely enlarging one event through an unattained comparator
limit must be replaced by the explicit tail-event limit above.

