# TAME R Reduction

## Registered cell

Assume the frozen R eligibility conditions

\[
y=b+t<x=a+s,qquad x\ge K_{edge}h_n,qquad
\bar t\le C_T^{-1}.
\]

On the initial-fit good event,

\[
\|\widehat\mu-\mu_0\|_2+
\|\widehat\pi-\pi_0\|_2+|\widehat\beta-\beta_0|
\le K_{fit}(x+y)=:\delta_{all}.
\]

Also `hat_pi in G_pi` and the HCS bridge gives
`G_pi in HCS(bar_t;n,nu_x)`. Since `t<=y<x` and
`h_n<=x/K_edge`, the frozen

\[
\lambda_R=(\bar t/\delta_{all})^2
\]

is finite and universally at most one.

## Substitution into Theorem 3.1

For a near-best `g in G_pi`, `||g-pi0||<=b+eta`, and

\[
\|g-\widehat\pi\|_2^2\le C\{y^2+h_n^2\},
\qquad
(\bar t+\|\widehat\pi-\pi_0\|_2)^2
\le C\{y^2+h_n^2\}.
\]

The first term satisfies, because `y<x`,

\[
b\delta_{all}\le Cb(x+y)\le 2Cbx.
\]

Thus the non-tail part of (3.3) is bounded by

\[
C\{bx+y^2+h_n^2\}=C\{T_\pi+q\}.
\]

The confidence-dependent part is

\[
C\sqrt{z/n}(x+y+b)+Cz/n,
\]

whose expectation is `O(q)`. The efficient influence average also has
expected absolute size `O(q)`.

## Event accounting and denominator

The R algorithm itself truncates the empirical residual-square denominator
below at `1/(2c)`, so there is no R zero denominator. The fixed initial-fit
failure is `O(exp(-c n x^2))`, the HCS failure is at most `1/n`, and the
Theorem 3.1 tail is integrable up to its fixed cap. Final clipping handles all
complements.

Consequently,

\[
E|\widehat\theta_R-\beta_0|\le C(q+T_\pi)
\]

conditionally on the same measurable-selection and source-Theorem-3.1
interfaces recorded for O.

## Disposition

`R REDUCTION SURVIVES AS A CONDITIONAL STATEMENT-LEVEL REDUCTION`.

As for O, the public v1 package does not expose the promised proof of the
generic theorem or a numerical interval for the `asymp` tuning.

