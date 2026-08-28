# Tail Integration Lemma

## Lemma

Let `Z` be a nonnegative random variable bounded by `B`. Suppose that for
`1<=z<=z_max`,

\[
P\{Z>K[R+\alpha\sqrt{z/n}+z/n]\}
\le c_1e^{-z}+p_0,
\tag{T1}
\]

where `alpha<=C`, `z_max=n/C0`, and the estimator is clipped so `B=O(1)`.
Then

\[
EZ\le C'\{R+n^{-1/2}+p_0+e^{-z_{max}}\}.
\tag{T2}
\]

## Proof independent of the R1 source reduction

Use `EZ=int_0^B P(Z>u)du`. The deterministic part contributes `KR`. For the
square-root tail, substitute
`u=K alpha sqrt(z/n)`; its integral is bounded by

\[
C\frac{\alpha}{\sqrt n}\int_1^\infty z^{-1/2}e^{-z}dz
\le Cn^{-1/2}.
\]

For the linear tail substitute `u=Kz/n`; the contribution is `O(1/n)`.
The constant bad-event probability contributes at most `B p0`, and the
uncontrolled region beyond `z_max` contributes at most
`B c_1 exp(-z_max)`. This proves (T2).

## Application to O/R

For O, `R=T_mu+h_n^2`, `alpha<=y+a<=2`, and

\[
p_0\le C e^{-cny^2}+e^{-n\bar s^2}.
\]

O eligibility makes the first term polynomially small; the second is at most
`1/n`. Hence `EZ<=C(q+T_mu)`.

For R the same argument uses `R=T_pi+h_n^2`, `alpha<=x+y+b<=3`, and
`p0<=C exp(-cnx^2)+exp(-n bar_t^2)`.

The efficient influence average is handled separately by
`E|n^-1 sum epsilon_i u_i/E u^2|<=Cq` using Cauchy--Schwarz and boundedness.

## Boundary

This lemma validates the high-probability-to-expected-L1 conversion whenever
the source inequality and fixed initial-fit event genuinely apply. It cannot
convert a deterministically wrong branch: the D counterexample has loss one
with probability one, so tail integration is irrelevant there.

