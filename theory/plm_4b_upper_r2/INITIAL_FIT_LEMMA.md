# Initial-Fit Lemma and Measurability Disposition

## Analytic theorem

Fix a public witness class whose difference class is pointwise measurable and
whose frozen oracle returns a Borel `tau_n=n^-8` approximate ERM. Under the
bounded Appendix PLM and its all-radii localized-complexity condition, there
are constants depending only on the fixed source regularity bound such that,
for every `z>=1`, with failure probability at most `C exp(-c z)` plus the
registered localized-process tail,

\[
\|\widehat\pi-\pi_0\|_2
\le C\{b+t+\sqrt{z/n}+n^{-4}\},
\tag{1}
\]

and

\[
|\widehat\beta_0-\beta_0|+\|\widehat\mu-\mu_0\|_2
\le C\{a+s+\sqrt{z/n}+n^{-4}\}.
\tag{2}
\]

## Localized process inequality

For a bounded multiplier `xi` with conditional mean zero and a difference
class satisfying the Appendix all-radii inequality at budget `r0`,
symmetrization conditional on the covariates gives, on every shell
`2^{j-1}rho<||f||_2<=2^j rho`,

\[
E\sup |(P_n-P)\xi f|
\le C R_n(2^j\rho;\partial G)
\le C r_0(2^j\rho)
\]

when `2^j rho>=r0`. Bounded-difference Bernstein concentration contributes
`C{2^j rho sqrt(z_j/n)+z_j/n}`. Taking
`z_j=z+2j` and summing the geometric failure probabilities yields, for all
`f in partial G`,

\[
|(P_n-P)\xi f|
\le C\{(r_0+\sqrt{z/n})\|f\|_2
+r_0^2+z/n\}.
\tag{3}
\]

The same symmetrization and contraction applied to `f^2` gives

\[
|(P_n-P)f^2|
\le C\{(r_0+\sqrt{z/n})\|f\|_2
+r_0^2+z/n\}.
\tag{4}
\]

For radii below `r0`, embed the class in the `r0` ball before applying the
same bound. Thus no star-shaped rescaling is used.

## Treatment ERM

Choose `g_pi in G_pi` with `||g_pi-pi0||_2<=b+epsilon`. The approximate basic
inequality, after writing `T=pi0(X)+u`, gives

\[
P_n(\widehat\pi-g_\pi)^2
\le2P_nu(\widehat\pi-g_\pi)
+2P_n(\pi_0-g_\pi)(\widehat\pi-g_\pi)+\tau_n.
\]

Apply (3)--(4), Cauchy--Schwarz to the fixed approximation term, and
`2vw<=v^2/4+4w^2`. The quadratic term is absorbed, giving

\[
\|\widehat\pi-g_\pi\|_2
\le C\{b+t+\sqrt{z/n}+\sqrt{\tau_n}\}.
\]

Triangle inequality and `epsilon downarrow0` prove (1).

## Joint coefficient/outcome ERM

Use comparator `(beta0,g_mu)` with `||g_mu-mu0||_2<=a+epsilon`. The same
basic inequality applies to

\[
v=(\widehat\beta_0-\beta_0)T+(\widehat\mu-g_\mu)(X).
\]

The scalar component has one-dimensional bounded complexity
`O(sqrt(z/n))`; the function component is controlled by (3)--(4). Population
curvature follows from `T=pi0(X)+u`, `E[u|X]=0`, and
`E[u^2|X]>=1/3`:

\[
E[\gamma T+h(X)]^2
=E[\gamma^2u^2]+E[\gamma\pi_0(X)+h(X)]^2
\ge c\{\gamma^2+\|h\|_2^2\}.
\tag{5}
\]

Apply (5), absorb the localized linear terms, and then add the comparator
error. This proves (2), including zero budgets and nonconvex classes; only the
approximate basic inequality is used, not first-order optimality.

## Frozen-radius consequences

At confidence `z0=16 log(en)`, (1)--(2) are dominated by the frozen public
radii `d_pi,d_all` whenever their corresponding branch is safe. The caps 6
and 18 are valid because every nuisance difference is pointwise at most six
and every coefficient difference at most six. The initial-fit bad event is
`O((en)^-c)` and hence contributes `O(q)` after scalar clipping.

## Measurability disposition

1. The source itself writes exact `argmin` programs and therefore already
   presupposes an optimization/measurability convention.
2. Pointwise-measurable/separable classes with a Borel approximate-ERM oracle
   make (1)--(2) ordinary-probability statements.
3. A literal arbitrary set-valued class description need not admit a Borel
   selector. Outer probability controls the displayed suprema, but does not
   by itself manufacture an ordinary measurable estimator.

R2 carries the source-compatible oracle convention explicitly. Whether that
is merely foundational or a material restriction is recorded in the final
assumption audit; it is not silently erased.

## Verdict

`INITIAL-FIT ANALYTIC LEMMA PASSES UNDER THE DECLARED SOURCE-COMPATIBLE MEASURABILITY CONVENTION`.

