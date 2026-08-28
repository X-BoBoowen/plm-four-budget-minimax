# Le Cam / Fuzzy-Hypothesis Reduction

Status: `ELEMENTARY-COMPLETE GIVEN THE CERTIFIED MIXTURE BOUND`.

## 1. Binary test induced by an estimator

Fix any estimator `hat beta` that knows the four public classes and all budgets. Let

\[
\psi=\mathbf1\{\widehat\beta\ge\Delta/2\}.
\]

Under the null mixture, `psi=1` implies absolute error at least `Delta/2`; under the alternative mixture, `psi=0` implies absolute error at least `Delta/2`.

Hence

\[
\frac12\mathbb E_{M_0^N}|\widehat\beta|
+\frac12\mathbb E_{M_1^N}|\widehat\beta-\Delta|
\ge\frac\Delta4
\{M_0^N(\psi=1)+M_1^N(\psi=0)\}.
\]

The minimum testing-error sum is `1-TV(M_0^N,M_1^N)`, so

\[
\frac12\mathbb E_{M_0^N}|\widehat\beta|
+\frac12\mathbb E_{M_1^N}|\widehat\beta-\Delta|
\ge\frac\Delta4\{1-\operatorname{TV}(M_0^N,M_1^N)\}.
\]

For all sufficiently large Core `n`, TV is at most `1/2`; therefore the Bayes risk is at least

\[
\frac\Delta8=\frac1{512}\rho^2.
\]

## 2. Embedding into the source minimax quantifiers

Both priors are supported in the same `P(F_mu,F_pi)`, and the estimator is allowed exactly the public class access of Appendix A.1. For every estimator,

\[
\sup_{P\in\mathcal P(F_\mu,F_\pi)}
\mathbb E_P|\widehat\beta-\beta(P)|
\]

dominates its equal-prior average over the two frozen mixtures. Taking the infimum over all estimators, and then using the source's outer supremum over class pairs, gives

\[
m\bigl(n,(\rho,0),(0,\rho)\bigr)
\ge\frac1{512}\rho^2
\]

for all sufficiently large `n` on `rho=n^-1/16`.

No restriction on computation or ignorance of the public class descriptions is imposed.

## 3. Constants

The constants `alpha=1/64` and `1/512` are numerical and independent of `n`, `rho`, the latent index, and the estimator.

## 4. Optional range and parametric baseline

After the Core certificate, the same inequalities apply whenever `rho<=1/4` and `N rho^2` is sufficiently large. In particular they cover

\[
\rho^2\ge Cn^{-1/2}
\]

for all sufficiently large `n`. Appendix A.1 independently gives `m>=c_q n^-1/2` on the same budget face. Therefore

\[
m\ge\max\{c_qn^{-1/2},\rho^2/512\}
\ge c\{n^{-1/2}+\rho^2\}.
\]

This uses a maximum of two valid lower bounds on the same minimax number, not an invalid addition of lower priors from different experiments.

## Reduction verdict

The Core target is certified, and the optional range follows without modifying the frozen family or divergence mechanism.
