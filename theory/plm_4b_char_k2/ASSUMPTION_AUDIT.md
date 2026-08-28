# Assumption Audit and Global Upper Reduction

## Question

Corollary 3.2 of TAME states its clean `o(q)` expansion only when
`a+s+b+t=o(1)`. That corollary alone cannot justify a global minimax upper.
The relevant source for the global reduction is instead the nonasymptotic
oracle inequality in TAME Theorem 3.1. This file checks every interface needed
to derive the rate upper; it does not silently promote Corollary 3.2.

## Source-to-TAME dictionary

| Appendix A.1 object | TAME object | Audit |
|---|---|---|
| `2n` i.i.d. tuples | two blocks `D1,D2` of size `n` | exact |
| scalar target `beta` | scalar PLM coefficient | exact |
| public `G_mu,G_pi` | initial-fit classes and branch reference class | exact; estimator may depend on them |
| approximation radii `a,b` | distance to `G_mu,G_pi` | source upper radii suffice |
| localized radii `s,t` | HCS radii | constant rescaling plus the threshold repair below |
| bounded `T,Y,beta,mu,pi` | bounded coefficient, nuisances and noises | source implies bounded `u=T-pi` and outcome residual with a universal constant |
| constant `E[u^2|X]=v>=1/3` | `E[u^2]>=1/c` | source is stronger |
| budgets known | branch and tuning chosen from rate bounds | permitted by Appendix A.1 |

The TAME theorem does not require a shared nuisance class in its two-learner
form: branch O uses `G_mu` as its reference and branch R uses `G_pi`.

## Initial estimates

On `D2`, restrict `beta` to the source's bounded interval, compute the joint
least-squares fit `(hat beta,hat mu)` over `G_mu`, and the least-squares fit
`hat pi` over `G_pi`, clipping if needed. The source `H_n` localized
inequality (which is available down to its declared radius, without TAME's
display-only lower threshold) gives, uniformly up to source constants,

\[
\|\widehat\mu-\mu_0\|_2+|\widehat\beta-\beta_0|
\lesssim a+s,
\qquad
\|\widehat\pi-\pi_0\|_2\lesssim b+t.
\tag{1}
\]

These estimates are independent of `D1`, belong to their public classes, and
are uniformly bounded. No truth or nuisance oracle is supplied.

## The two nonasymptotic branch bounds

Apply Theorem 3.1(O) with reference `G_mu`, a near-best `g_mu`, and
`delta_pi` from (1). Its deterministic nuisance terms are bounded by

\[
T_\mu=a(b+t)+(a+s)^2.
\tag{2}
\]

Apply Theorem 3.1(R) with reference `G_pi`. Its `delta_all` is bounded by
`a+s+b+t`; the approximation, initial-fit, and quadratic terms are absorbed
by

\[
T_\pi=b(a+s)+(b+t)^2.
\tag{3}
\]

Theorem 3.1 permits the two branch bounds under their respective reference
classes. Since both classes and all budget bounds are public, the minimax
estimator may run the applicable branches and select the smaller certified
public bound. This is the paper's two-learner mechanism and yields
`min{T_mu,T_pi}` up to universal constants; no unknown realized error is used
for selection.

## Critical-radius threshold

TAME defines its HCS critical radius above `sqrt(log n/n)`, while Appendix A.1
allows smaller radii, including zero for a singleton. Replace a reference
radius `r` by

\[
\bar r=C\{r\vee\sqrt{\log(n)/n}\}.
\]

The source localized inequality continues to hold at all radii above
`bar r`. Only the *reference-class stochastic term* in Theorem 3.1 is
inflated; the opposite-side initial errors remain the source bounds (1).
Consequently the change contributes at most `C log(n)/n`, not a linear
approximation-times-threshold term. It is bounded by a universal multiple of
`q=n^{-1/2}` (with finitely many small `n` absorbed into the constant). This
repair changes no nonparametric term.

The theorem also asks that the reference stochastic radius be below a fixed
source constant. Let `eta>0` be a smaller fixed constant for which either
branch is valid whenever its repaired reference radius is below `eta/2`.
For all sufficiently small `n`, `q` itself is a fixed constant and clipping
handles the risk, so consider the remaining `n` where the display-threshold
repair is below `eta/4`.

- If `s,t>=eta`, then `X>=M>=eta^2`; clipping handles the risk.
- If `s>=eta` and either `t>=eta/2` or `b>=eta/2`, then respectively
  `M>=eta^2/4` or `P=s(b wedge s)>=eta^2/2`, so clipping again handles it.
  Otherwise `b,t<eta/2`, the R/T_pi branch is valid, and because
  `b<=s,t<=s`,
  \[
  T_\pi=ab+bs+b^2+2bt+t^2
  \le AB+3P+2M\le3X.
  \]
- Symmetrically, if `t>=eta`, the only nonconstant case has
  `a,s<eta/2`. The O/T_mu branch is valid and, since `a<=t,s<=t`,
  \[
  T_\mu=ab+at+a^2+2as+s^2
  \le AB+3O+2M\le3X.
  \]
- If `s,t<eta`, both repaired reference branches are valid and the Gate-1
  algebra applies.

This exhaustive fixed-threshold partition proves that the small-radius
condition changes only the universal constant; it leaves no uncovered budget
cell.

## From high probability to expected minimax risk

Theorem 3.1 holds for every tail parameter `x in [1,n/C]` with an error term
of the form

\[
C\sqrt{x/n}\{1+\text{bounded nuisance rates}\}+Cx/n
\]

and failure probability `C exp(-x)+exp(-n\bar r^2)`. Integrating this tail,
rather than fixing `x=log n`, contributes `Cq`. The repaired radius makes the
second failure probability at most polynomially small; clipping the final
estimate to the source target interval makes its expected contribution at
most `C/n<=Cq`. Therefore the result is an expected-absolute-error bound.

All constants in this conversion depend only on the fixed boundedness and
variance constants. Taking the supremum over source-admissible class pairs is
therefore legitimate, and the estimator is allowed to be class- and
budget-aware under the frozen `sup_F inf_hat-theta` order.

## Derived global current upper

Combining the unconditional Appendix A.1 procedures with the two TAME
branches gives

\[
m(n,(a,s),(b,t))
\lesssim q+\min\{A,D,T_\mu,T_\pi\}
\tag{4}
\]

for the entire legal budget cube. Equation (4) is a theorem reduction from
TAME Theorem 3.1 plus clipping/tail integration; it is not the literal claim
of Corollary 3.2 and does not retain that corollary's consistency assumption.

## Assumptions not introduced

The reduction uses no shared class, convexity, sparsity, smoothness,
truth-level nuisance estimate, homoskedastic outcome noise, binary treatment,
or computational efficiency. Existence/measurability conventions are the same
black-box optimization conventions already used by the source upper theorem.

## Verdict

`UPPER-ASSUMPTION INTERFACE PASSES AFTER NONASYMPTOTIC THEOREM-3.1 REDUCTION`.
