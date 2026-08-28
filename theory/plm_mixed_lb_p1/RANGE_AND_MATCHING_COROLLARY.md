# Range and Matching Characterization

## Core matching statement

The controlling primary source, Gu--Yin--Cai--Fan (2026), Theorem A.1, concerns the same `2n`-observation PLM minimax object, expected absolute loss, public tailored black-box classes, and four `H_n` budgets. Its upper bound is

\[
m(n,(a,s),(b,t))
\lesssim n^{-1/2}
+[a+s^2]\wedge[(a+s)(b+t)].
\]

On `(a,s;b,t)=(rho,0;0,rho)` this becomes

\[
m(n,(\rho,0),(0,\rho))
\lesssim n^{-1/2}+\rho^2.
\]

For the Core sequence `rho=n^-1/16`, `n^-1/2<=rho^2`. Combining the source upper with the proved P1 lower gives

\[
m(n,(\rho,0),(0,\rho))\asymp\rho^2
\]

for all sufficiently large `n`. This is a rate characterization only along the asymmetric Core face/sequence, not a four-budget characterization.

## Separate range proposition

**Proposition.** There exist universal `c,C,C_0>0` and `n_1` such that, for every `n>=n_1` and every `rho` satisfying

\[
C_0n^{-1/2}\le\rho^2\le1/16,
\]

the same family with `gamma=rho/64`, `Delta=rho^2/64`, and `p=ceil(exp(8n rho^2))` gives

\[
c(n^{-1/2}+\rho^2)
\le m(n,(\rho,0),(0,\rho))
\le C(n^{-1/2}+\rho^2).
\]

### Verification

The upper bound is the source-exact substitution above. All class-membership and probability inequalities are uniform for `rho<=1/4`. The mixture calculation is unchanged, and its TV upper bound tends to zero uniformly over the displayed range because `N rho^2>=2C_0 sqrt(n)`. Hence the construction gives `m>=rho^2/512` for sufficiently large `n`.

The lower half of Gu et al. Theorem A.1 independently includes the universal parametric term `c_q n^-1/2` on the same minimax face. Therefore

\[
m\ge\max\{c_qn^{-1/2},\rho^2/512\}
\ge c(n^{-1/2}+\rho^2).
\]

This combines two valid lower bounds on the same minimax number by a maximum. It does not add the risks of two priors.

## Boundary

The proposition is separate from the frozen Core theorem. It adds no mirror face and makes no claim outside the displayed range.
