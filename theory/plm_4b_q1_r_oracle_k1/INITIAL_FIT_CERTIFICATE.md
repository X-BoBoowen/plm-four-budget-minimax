# R-Safe Initial-Fit Certificate

Let `r=bar t`, `w_z=sqrt(z/n)`, and `rho=rho_n`.  Fix a legal Q1/M1 pair
and a law in that pair.

## All-z statement

There are frozen-DAG constants `c,K` such that for every `1<=z<=cn`, on a
D2 event of failure at most `K exp(-z)`, the M1 first-within-`tau_n`
approximate least-squares fits satisfy

`||hat pi-pi0||_2 <= K_fit{b+t+r+w_z+rho}`,                                      (IF1)

and

`|hat beta0-beta0|+||hat mu-mu0||_2
 <= K_fit{a+s+bar s+w_z+rho}`.                                                    (IF2)

On an R-safe cell, `bar s<=C_rad(s+h_n)<=C_rad(x+r)`, hence

`|hat beta0-beta0|+||hat mu-mu0||_2+||hat pi-pi0||_2
 <= K{d_all+w_z}`.                                                               (IF3)

The deterministic/base-confidence part is uniformly dominated by `d_all`.
For arbitrary `z`, the explicit `w_z` in (IF3) is necessary and is retained;
no claim that `d_all` alone dominates an arbitrary-confidence deviation is
made.

## Treatment basic inequality

For deterministic represented `g_pi` with
`||g_pi-pi0||_2<=b+epsilon`, put `h=hat pi-g_pi` and
`r_pi=g_pi-pi0`.  Approximate minimization gives

`P2 h^2 <= 2P2(u h)-2P2(r_pi h)+tau_n`.

The K0 localized multiplier and quadratic events, instantiated with the
frozen `K_H`, give

`|P2(u h)|+|(P2-P)(r_pi h)|+|(P2-P)h^2|
 <=K_H{(t+r+w_z)||h||_2+(t+r+w_z)^2}`.

The population comparator term is at most `(b+epsilon)||h||_2`.  The fixed
Young coefficients used in R3 absorb the required fractions of `||h||_2^2`;
their total coefficient is below the DAG node
`K_fit=up2(64K_H B0^2(1+v_-^{-1}))`.  Taking square roots and then
`epsilon downarrow 0` proves (IF1).  The positive tolerance enters as
`sqrt(tau_n)=rho_n`; no exact ERM is used.

## Joint basic inequality

For a deterministic represented `g_mu` with
`||g_mu-mu0||_2<=a+epsilon`, write
`gamma=hat beta0-beta0`, `h_mu=hat mu-g_mu`, and
`v_gamma=gamma T+h_mu(X)`.  The exact population curvature is

`P v_gamma^2=v gamma^2+||gamma pi0+h_mu||_2^2
 >=[v_-/{2(1+B0)^2}]{gamma^2+||h_mu||_2^2}`.

The scalar multiplier, the `Delta G_mu` multiplier, their fixed comparator
terms and the quadratic process are all rows I04--I06 of K0.  The same
frozen Young coefficients and the displayed curvature put their total below
`K_fit`.  The objective-value tolerance contributes `rho_n`.  Letting the
deterministic comparator slack decrease to zero proves (IF2).

## M1 and common-event legality

Every supremum is over a countable represented difference class before the
data-selected index is substituted.  First-within-tolerance selection is
Borel.  D2 fit events, K0 D2 R moments, D1 covariate moments, and the later
conditional D1 treatment/outcome events use the same finite confidence
allocation, so their intersection still has failure `K exp(-z)` uniformly
over the fixed pair and law.

## Frozen `d_all` domination

Put `A=x+y+r+rho`.  Since `d_all=min{B_all,K_d A}`:

- if the cap is inactive, the DAG has `K_d>=K_fit` and its explicit factor
  64 dominates the fixed expansions above, so every deterministic fit radius
  is at most `d_all`;
- if the cap is active, `d_all=B_all`, which is the frozen trivial envelope
  on the sum of the three fit errors.

At the base confidence `w_z<=r`, (IF3) is therefore `<=K d_all`.  For larger
`z`, it is `<=K(d_all+w_z)` and the second term is carried into the tail.

The argument includes `s=0,t=0,b=0`.  When `t=0`, `r=C_rad h_n>0`; when
`b=0`, represented comparator slack is sent to zero.  For `n=1`, the final
clipping bound is used whenever a nontrivial concentration assertion would
have a vacuous right-hand probability.
