# Frozen Source and Candidate Envelopes

Freeze time: `2026-08-14T13:04:41.0772060+08:00`.

Status: `FROZEN / NO RESULT OBSERVED`.

## Source-exact unconditional layer

Gu--Yin--Cai--Fan Appendix A.1, Theorem A.1, states for every legal four
budget tuple

\[
m\lesssim q+\min\{A,D\},
\qquad
m\gtrsim q+AB+M,
\]

where

\[
A=a+s^2,\quad B=b+t^2,\quad M=(s\wedge t)^2,
\quad D=(a+s)(b+t).
\]

This layer has the exact Appendix A.1 expected-absolute-risk minimax
quantifiers and is valid on `[0,1]^4` up to universal constants.

## Source-exact TAME-2 layer

TAME Corollary 3.2 defines total nuisance rates
`delta_mu=a+s` and `delta_pi=b+t` and, under Conditions 2.1 and 3.2 plus

\[
a+s+b+t=o(1),
\]

gives, with high probability,

\[
|\widehat\theta_{\rm TAME-2}-\theta_0-\widehat\phi_{\rm PLM}|
\lesssim \min\{T_\mu,T_\pi\}+R_{\rm TAME-2},
\]

with `R_TAME-2=o(q)` and

\[
T_\mu=a(b+t)+(a+s)^2,
\qquad
T_\pi=b(a+s)+(b+t)^2.
\]

The result assumes separate public classes satisfying the paper's HCS
conditions, uniformly bounded initial fits from the second sample, the PLM
conditions, and the stated consistency regime. It is an asymptotic
high-probability upper. Clipping/integration and uniformity are required before
using it as an expected-risk minimax upper; K2 must audit that step.

## Frozen current-envelope interpretation

In jointly consistent sequences where the TAME assumptions and expected-risk
conversion are valid, the candidate current upper envelope is

\[
U_{\rm current}=q+\min\{A,D,T_\mu,T_\pi\}+o(q).
\]

Outside that regime, the only frozen source-exact global upper is

\[
U_{\rm global}=q+\min\{A,D\}.
\]

K2 may not cite `T_mu` or `T_pi` as an unconditional upper on all of
`[0,1]^4`.

## Frozen candidate lower

\[
L_\star=q+AB+M+t(a\wedge t)+s(b\wedge s).
\]

Status: `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED`.

## Algebraic gate

Writing

\[
X_\star=AB+M+t(a\wedge t)+s(b\wedge s),\qquad
V=\min\{A,D,T_\mu,T_\pi\},
\]

Gate 1 asks whether universal `0<c<C<infinity` exist with

\[
cX_\star\le V\le CX_\star
\]

for every point in `[0,1]^4`. Because the same nonnegative `q` is added to
both sides, such comparability would imply comparability of `q+X_star` and
`q+V`; `q` cannot repair a counterexample in a nonparametric-dominant
sequence.

Even if this pure algebraic gate passes, a statistical full-characterization
claim is restricted to the domain on which the current upper is source-valid.

