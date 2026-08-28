# Frozen Global Upper Theorem and Estimator

Freeze time: `2026-08-14T13:49:14.6577657+08:00`.

Status: `CANDIDATE — UNPROVED AT FREEZE`.

## Candidate theorem

There should exist a universal constant `C<infinity` such that, for every
integer `n>=1`, every `(a,s,b,t) in [0,1]^4`, every
`F_mu in H_n(a,s)` and `F_pi in H_n(b,t)`, and every associated public
black-box witness pair `(G_mu,G_pi)`, the class- and budget-aware estimator
defined below is measurable and satisfies

\[
\sup_{P\in\mathcal P(F_\mu,F_\pi)}
\mathbb E_{P^{2n}}|\widehat\beta-\beta(P)|
\le C L_\star(n,a,s,b,t).
\tag{F1}
\]

Consequently, after taking the source `sup` over public class pairs,

\[
m(n,(a,s),(b,t))\le C L_\star(n,a,s,b,t).
\tag{F2}
\]

All quantifiers are finite-sample. No `o(1)`, consistency sequence, hidden
budget-dependent threshold, or post-data branch choice is permitted.

## Frozen constants and notation

Let

\[
q=n^{-1/2},\quad h_n=\sqrt{\log(en)/n},\quad
x=a+s,\quad y=b+t,
\]

\[
T_\mu=ay+x^2,\qquad T_\pi=bx+y^2.
\]

`C_T`, `K_fit`, `K_edge`, and `n_0` denote fixed universal constants whose
existence must be certified from the primary TAME theorem and the independent
initial-fit proof. They are not data- or budget-dependent and may not be
changed after an R1 result is observed. Set

\[
\bar s=s\vee h_n,\qquad \bar t=t\vee h_n,
\qquad \tau_n=n^{-8}.
\]

If the source constants cannot be made into fixed constants supporting the
algorithm below, the candidate fails rather than being retuned.

## Frozen approximate initial fits

On the second split `D_2`, select a `tau_n`-approximate minimizer

\[
(\widetilde\beta,\widetilde\mu)\in[-3,3]\times G_\mu
\]

of the joint empirical squared loss and a `tau_n`-approximate minimizer
`\widetilde\pi in G_pi` of the treatment squared loss. Each selector must be
Borel measurable as a function of the data and the supplied public class
description. Approximation is in objective value. Nonattainment of the exact
infimum is not a reason to leave the estimator undefined.

The proof may use clipping only if the clipped function remains in the exact
reference class required by the TAME branch. Otherwise clipping is restricted
to the final scalar estimate.

## Four frozen candidate procedures

1. **A:** the source one-learner SADE procedure using `G_mu`, the above joint
   fit, `M=18`, `v_hat=1`, and fixed penalty `lambda_A=q`; all minimizations
   are `tau_n`-approximate measurable minimizations.
2. **D:** the cross-fitted/held-out DML score using the two initial fits, with
   its empirical denominator truncated below at the fixed source-regularity
   constant `1/6`.
3. **O:** TAME Algorithm 1, branch O, `G_0=G_mu`, with
   `delta_pi=K_fit*y` and
   `lambda_O=(bar_s/delta_pi)^2`; it is eligible only under the rule below.
4. **R:** TAME Algorithm 1, branch R, `G_0=G_pi`, with
   `delta_all=K_fit*(x+y)` and
   `lambda_R=(bar_t/delta_all)^2`; it is eligible only under the rule below.

The adversarial weight programs in A/O/R use `tau_n`-approximate measurable
minimizers. If a finite approximate minimizer does not exist, that candidate
is ineligible; the proof must show that this cannot happen when it is selected
or trigger a fatal gate.

## Predetermined eligibility and selection

Define deterministic scores

\[
S_A=A,\qquad S_D=xy.
\]

Set `S_O=T_mu` only if

\[
x\le y,\quad y\ge K_{edge}h_n,\quad \bar s\le C_T^{-1};
\]

otherwise set `S_O=+infinity`. Set `S_R=T_pi` only if

\[
y<x,\quad x\ge K_{edge}h_n,\quad \bar t\le C_T^{-1};
\]

otherwise set `S_R=+infinity`.

For `n>=n_0`, choose the first minimizer in the fixed order
`A,D,O,R` of `(S_A,S_D,S_O,S_R)` and run only that candidate. The choice
depends solely on `(n,a,s,b,t)` and frozen constants. It never depends on
realized fit quality, realized denominators, candidate output values, or a
minimum over estimates. For `n<n_0`, output `0`.

Finally clip the selected scalar to `[-3,3]`.

## Registered zero conventions

- A TAME branch is never eligible with a zero denominator in its displayed
  tuning ratio.
- If `x=y=0`, the fixed-order rule selects A or D, not O/R.
- Every occurrence of `0/0`, an empty optimization set, or an infinite
  adversarial objective must be handled by the frozen eligibility/fallback
  rule; it cannot be resolved after seeing data.

## Required proof identity

The intended reduction is

\[
\mathbb E|\widehat\beta-\beta_0|
\lesssim q+\min\{A,D,T_\mu,T_\pi\}
\lesssim L_\star,
\]

where the second comparison is inherited from K2. R1 must prove the first
comparison for the exact estimator above. A consistency-only Corollary 3.2
statement is inadmissible.

