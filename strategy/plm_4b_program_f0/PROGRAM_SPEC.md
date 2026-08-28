# PLM Four-Budget Formal Program Specification

Freeze time: `2026-08-14T17:38:47.4538502+08:00`.

Status: `FROZEN FORMAL OBJECT; NOT A NOVELTY OR PAPER CLAIM`.

## Scientific object

The program studies estimation of the partially linear coefficient with
black-box outcome and propensity nuisance classes under four separately
declared budgets:

- `a`: outcome approximation budget;
- `s`: outcome stochastic/estimation budget;
- `b`: propensity approximation budget;
- `t`: propensity stochastic/estimation budget.

All sampling, boundedness, overlap, envelope, loss, class-regularity, and
minimax quantifiers are those fixed in the validated K2/R3 model. The formal
class universe is M1: every public class comes with a fixed countable
pointwise-dense measurable representation; empirical objectives and selected
approximate minimizers are measurable; the estimator is an ordinary Borel
sample function.

M1 is a model convention, not a claim of equivalence to arbitrary uncoded
nonseparable set-valued collections. It includes the finite lower-bound
dictionaries and the usual finite, parametric, VC/separable, RKHS, and
standard-coded neural-network examples satisfying the frozen envelopes.

## Validated theorem package

With `q=n^-1/2`,

\[
X=(a+s^2)(b+t^2)+(s\wedge t)^2+t(a\wedge t)+s(b\wedge s),
\]

the established M1 minimax law is

\[
m_{M1}(n,(a,s),(b,t))\asymp q+X.
\]

The upper side uses a measurable public O/R estimator, public total-budget
selector, safe fallback, and independent branch analyses. The lower package
contains source/anchored terms plus independent finite-dictionary
orientations `t(a wedge t)` and `s(b wedge s)`, their valid minimax
combination, and positive thickening.

For

\[
A=a+s^2,\quad B=b+t^2,\quad D=(a+s)(b+t),
\]

\[
T_\mu=a(b+t)+(a+s)^2,\qquad
T_\pi=b(a+s)+(b+t)^2,
\]

the structural comparators satisfy

\[
V=\min\{A,D,T_\mu,T_\pi\}\asymp X,
\qquad
W=\min\{T_\mu,T_\pi\}\asymp X.
\]

The exact established constants are `(1/5)X <= V <= 6X` and
`(1/5)X <= W <= 24X`; the public O/R selector incurs only a constant factor.

## Candidate paper-level contribution stack

1. A matching M1 four-budget minimax characterization.
2. Two independent capacity-truncated cross orientations.
3. A phase map identifying when classical product-rate intuition is correct
   and when it misses a polynomially larger term.
4. An estimator-level consequence: which nuisance orientation to target from
   public budgets, with an explicit known-budget limitation.

This stack is a formal program asset at 65%. Its novelty, significance, ICLR
fit, and publication allocation are deliberately unresolved at freeze.

## Non-claims

The program does not claim arbitrary-class measurability, budget adaptation,
unknown-budget selection, computational efficiency beyond the declared
black-box/approximate-oracle interface, experimental validation, priority,
or a manuscript-ready result. Algebraic equivalence lemmas organize the
theorem; they are not themselves the claimed statistical breakthrough.

## Amendment F0-M-001 — structural comparator transcription (2026-08-14T17:40:16.9338070+08:00)

The originally frozen display transcribed the first comparator in `V` as
`AB`. The K2 authority defines it as `A=a+s^2`; this file now reads
`V=min{A,D,T_mu,T_pi}`. The error was detected while organizing the existing
theorem hierarchy, before any F0 web retrieval, new theorem comparison,
review result, or terminal. The four-budget rate, all gates, and all terminal
meanings are unchanged.
