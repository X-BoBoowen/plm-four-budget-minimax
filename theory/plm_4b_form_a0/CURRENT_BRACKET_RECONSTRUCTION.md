# Current Four-Budget Bracket Reconstruction

## Notation and common units

Let

\[
q=n^{-1/2},\quad A=a+s^2,\quad B=b+t^2,\quad
D=(a+s)(b+t),\quad M=\min\{s,t\}^2.
\]

All displays below are in expected absolute-error units for the frozen experiment. `A` is the one-sided SADE outcome rate, `D` is the standard DML product, `AB+M` is the Appendix A.1 lower expression.

## 1. Source-exact Appendix A.1 bracket

Theorem A.1 of arXiv:2606.06368v1 states, for every `(a,s),(b,t) in [0,1]^2`,

\[
m(n,(a,s),(b,t))\lesssim
U_{A1}:=q+\min\{A,D\},
\]

and

\[
m(n,(a,s),(b,t))\gtrsim
L_{A1}:=q+AB+M.
\]

The upper combines the paper's SADE estimator with DML using source-granted knowledge of the budgets. The lower combines hard `L_infty`-ball and sparse-linear subclasses, but the theorem does not claim that every summand comes from one common hard family. The outer class/risk experiment, absolute loss, sample size, nuisance bounds, and constant conditional residual variance are the same on both sides.

## 2. Term-by-term status

| Term | Upper status | Lower status | Audit label |
|---|---|---|---|
| `q` | present in both upper branches | present | **matching** |
| `a b` | contained in `D`; contained in `A` when the other side is hard | contained in `AB` | **matching in approximation-dominated regimes; regime-dependent otherwise** |
| `a t` | present linearly in `D` | only `a t^2` through `AB` | **upper only; potentially divergent** |
| `s b` | present linearly in `D` | only `s^2 b` through `AB` | **upper only; potentially divergent** |
| `s t` | present in `D` | replaced by `min(s,t)^2` plus `s^2t^2` | **regime-dependent; equal-order when `s~t`, divergent in Appendix A.1 when asymmetric** |
| `a` | present in `A` | present as `aB` | **matching when `B~1`; otherwise potentially incomparable** |
| `s^2` | present in `A` | present as `s^2B` and/or `M` | **matching when propensity is hard or `t>=s`; otherwise potentially incomparable** |
| `a t^2` | dominated by `a t` in DML | present | **lower term dominated by source upper, not independently matched** |
| `s^2 b` | dominated by `s b` in DML | present | **lower term dominated by source upper, not independently matched** |
| `s^2 t^2` | dominated by `s t` | present | **dominated on both sides whenever a larger stochastic term is active** |
| `M=min(s,t)^2` | not explicit in the two 2606 upper branches | present | **lower only in form; source upper may match it on diagonal** |

All comparisons are up to fixed constants; no claim is made by subtracting the displayed upper and lower bounds.

## 3. July 2026 forward upper result

Gu (2026), arXiv:2607.21541v1, was submitted after the controlling paper. Its Corollary 3.2 gives, under `delta_mu=a+s=o(1)`, `delta_pi=b+t=o(1)`, a high-probability two-learner TAME bound with nuisance remainder

\[
T_\mu=a(b+t)+(a+s)^2,
\qquad
T_\pi=b(a+s)+(b+t)^2,
\]

and an `o(q)` remainder. Thus the best currently published per-instance upper envelope in the jointly consistent regime is

\[
U_{\mathrm{fwd}}
=q+\min\{A,D,T_\mu,T_\pi\}+o(q).
\]

TAME uses the same `2n` tuples, separate black-box classes, bounded PLM, approximation radii, and localized-complexity stochastic radii. The frozen Appendix A.1 subclass implies TAME's bounded-noise and nondegenerate-variance conditions. Clipping the target estimate to `[-3,3]` and integrating the displayed tails is an elementary route from high-probability absolute error to expected absolute error. However, the paper does **not** state a full `H_n` four-budget minimax theorem matching `L_A1`; the `o(q)` remainder and consistency restriction must remain visible.

For one shared learner with one stochastic radius `r`, Corollary 2.2 and Proposition 2.3 of arXiv:2607.21541v1 match at `q+ab+r^2`. This closes a three-budget shared-class subexperiment, not the four-independent-budget experiment.

## 4. Effect of the forward result

- Pure stochastic asymmetry is no longer a live four-budget gap: if `a=b=0`, TAME selects the easier side and attains `q+min(s,t)^2` up to dominated squares.
- The mirror one-learnable/one-unlearnable boundary is also closed: when `a~1,s=0,b=0,t->0`, the R-branch gives `q+t^2`.
- The mixed approximation--stochastic terms remain open. In particular `a>0,s=0,b=0,t>0` leaves a lower `a t^2` versus a current upper of order `min(a t,t^2)`; the mirror case leaves `s^2b` versus `min(sb,s^2)`.

## 5. Regime restrictions and constants

- `U_A1` and `L_A1` are source-exact finite-budget rate statements on all `[0,1]^4` legal regimes.
- `U_fwd` is a current theorem-level improvement only along jointly consistent sequences and carries a stated higher-order remainder. Outside that regime the controlling upper remains `U_A1`.
- All expressions use absolute risk. Jin--Syrgkanis anchored quantile/lower-risk theorems and Balakrishnan--Kennedy--Wasserman squared-risk results are not silently converted into this bracket.
- The current exact bracket is not closed: the remaining mixed cross regimes below have diverging `U_fwd/L_A1` while both sides refer to legal subclasses of the frozen experiment.
