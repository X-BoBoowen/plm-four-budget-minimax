# D/A Redundancy Lemma

Status: `PROVED AND FROZEN BEFORE R2 ESTIMATOR DESIGN`.

## Definitions

For `(a,s,b,t) in [0,1]^4`, let

\[
x=a+s,\qquad y=b+t,
\]

\[
A=a+s^2,\qquad D=xy,
\]

\[
T_\mu=ay+x^2,\qquad T_\pi=bx+y^2,
\]

and

\[
W=\min\{T_\mu,T_\pi\},\qquad
V=\min\{A,D,T_\mu,T_\pi\}.
\]

## Theorem

For every `(a,s,b,t) in [0,1]^4`,

\[
\boxed{V\le W\le4V}.
\tag{1}
\]

Consequently, if

\[
X=(a+s^2)(b+t^2)+(s\wedge t)^2
  +t(a\wedge t)+s(b\wedge s),
\]

then the frozen K2 comparison `(1/5)X <= V <= 6X` implies

\[
\boxed{\frac15X\le W\le24X}.
\tag{2}
\]

Thus the A and D *rate expressions* are redundant up to universal constants.
This statement does not execute, validate, or revive either A or D estimator.

## Proof of the lower comparison

Because the set minimized in `V` contains both quantities minimized in `W`,

\[
V\le W.
\]

This remains true at all boundary and tie points.

## Proof of the upper comparison

Choose any candidate attaining `V`. The following cases are exhaustive even
when several candidates tie.

### Case 1: `V=T_mu` or `V=T_pi`

If `V=T_mu`, then `W<=T_mu=V`, while the lower comparison gives `V<=W`.
Hence `W=V`. The same argument applies when `V=T_pi`.

### Case 2: `V=D`

If `x<=y`, then `a<=x`, and therefore

\[
T_\mu=ay+x^2\le xy+xy=2D.
\]

If `y<x`, then `b<=y`, and therefore

\[
T_\pi=bx+y^2\le xy+xy=2D.
\]

Thus in both subcases `W<=2D=2V`.

### Case 3: `V=A`

Since `b,t<=1`, `y=b+t<=2`. Since `a<=1`, `a^2<=a`, and

\[
(a+s)^2\le2a^2+2s^2\le2(a+s^2)=2A.
\]

Consequently,

\[
T_\mu=ay+x^2
\le2a+2(a+s^2)
\le4A=4V.
\]

Hence `W<=T_mu<=4V`.

Combining the three cases proves (1). Combining (1) with the frozen K2
comparison proves (2).

## Boundary and tie audit

- If all budgets vanish, then `V=W=0`.
- The proof does not divide by a budget or assume strict inequalities.
- If `V` has several minimizers, selecting any attaining category above gives
  a valid bound; no estimator-level choice is being made.
- The constant four is needed only for the `V=A` analytic route and is not
  claimed optimal.

## Evidence classification

This file is the complete evidence for the lemma. Any later rational grid is
only a transcription and falsification check. A grid non-hit is not used in
the proof.

## Gate disposition

`R2 ALGEBRA GATE PASSES — A/D PROCEDURES ARE RATE-REDUNDANT BUT REMAIN PROHIBITED`.
