# High-Probability to Expected-Absolute-Risk Lemma

## Lemma

Let `Z` be clipped so `0<=Z<=6`. Suppose, jointly with a fixed initial-fit
event of failure probability `p_fit`, that for every `z in [1,n/C]`,

\[
P\{Z>K[R+\alpha\sqrt{z/n}+z/n]\}
\le C_1e^{-z}+p_{fit}+p_{HCS},
\tag{1}
\]

where `alpha` is uniformly bounded. Then

\[
EZ\le C'\{R+n^{-1/2}+p_{fit}+p_{HCS}+e^{-n/C}\}.
\tag{2}
\]

## Proof

Use `EZ=int_0^6 P(Z>u)du`. The deterministic offset contributes `KR`. For
the square-root term use `u=K alpha sqrt(z/n)`:

\[
\int_1^\infty C e^{-z}\frac{K\alpha}{2\sqrt{nz}}dz
\le Cn^{-1/2}.
\]

For the linear term use `u=Kz/n`, giving `O(n^-1)`. The two fixed bad-event
probabilities contribute at most six times their probabilities. Beyond the
allowed confidence range, clipping contributes `6e^{-n/C}` after evaluating
(1) at its endpoint. This proves (2).

## R2 accounting

The initial-fit event is taken at confidence proportional to `log(en)`, so
`p_fit<=C(en)^-c<=Cq`. The HCS event satisfies
`p_HCS<=e^{-n bar_r^2}<=(en)^-16<=q`. The efficient influence average obeys

\[
E\left|n^{-1}\sum_i\epsilon_i u_i/E[u^2]\right|
\le Cn^{-1/2}
\]

by Cauchy--Schwarz, conditional centering, boundedness, and the variance lower
bound.

The lemma is uniform in budgets, classes, and distributions once the source
regularity constant is fixed. It does not validate an unproved O/R oracle
inequality; it only converts one after it has been established.

## Verdict

`EXPECTED-RISK CONVERSION PASSES CONDITIONALLY ON A VALID BRANCH ORACLE BOUND`.
