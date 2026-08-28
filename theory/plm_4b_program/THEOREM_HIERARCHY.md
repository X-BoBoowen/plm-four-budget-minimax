# PLM Four-Budget Theorem Hierarchy

Status: `CONSOLIDATED FROM VALIDATED K2/R3 ASSETS; NO NEW PROOF CLAIM`.

Let

\[
q=n^{-1/2},\quad A=a+s^2,\quad B=b+t^2,
\]

\[
M=(s\wedge t)^2,\quad O=t(a\wedge t),\quad P=s(b\wedge s),
\]

\[
X=AB+M+O+P.
\]

## Main minimax theorem under M1

There are constants `0<c<C<infinity`, depending only on the fixed envelope,
variance, and regularity tuple, such that for every `n>=1` and every legal
`(a,s,b,t) in [0,1]^4`,

\[
c(q+X)\le m_{M1}(n,(a,s),(b,t))\le C(q+X).
\]

The infimum is over ordinary Borel estimators available under M1; it precedes
the supremum over legal public class pairs and distributions.

## Upper theorem

The R3 estimator uses measurable `tau_n`-approximate initial fits, a public
total-budget O/R selector, safe fallback, and clipping. It uses only public
data, classes/representations, and budgets. For every fixed M1 class pair,

\[
\sup_{P\in\mathcal P_{M1}}
E_P|\widehat\beta-\beta(P)|\le C_U(q+X).
\]

On safe cells the separate branch results are

\[
E|\widehat\beta_O-\beta|\lesssim q+T_\mu,
\qquad
E|\widehat\beta_R-\beta|\lesssim q+T_\pi,
\]

where

\[
T_\mu=a(b+t)+(a+s)^2,
\qquad
T_\pi=b(a+s)+(b+t)^2.
\]

The public rule chooses O when `a+s<=b+t` and R otherwise; its selected
target is at most `2W`, where `W=min{T_mu,T_pi}`. Unsafe cells are covered by
the fixed constant fallback. Near-best population approximants enter only
the analysis.

## Lower theorem package

### Source/anchored package

The existing source lower theorem supplies

\[
m_{M1}\gtrsim q+AB+M.
\]

### Orientation O

The finite Walsh fuzzy family proves globally

\[
m_{M1}\gtrsim O=t(a\wedge t).
\]

It fixes an outcome singleton learner, encodes the outcome approximation
amplitude `u=a wedge t`, and uses a propensity dictionary of log-cardinality
proportional to `n t^2`. The two fuzzy labels share the observed interaction
channel while their coefficients differ by order `ut`.

### Orientation P

A separately certified Walsh family proves globally

\[
m_{M1}\gtrsim P=s(b\wedge s).
\]

It moves the finite dictionary to the outcome class, approximates propensity
by a singleton, and includes an independent residual-variance safety
contraction. It is not obtained by a formal relabeling of Theorem O.

### Legal combination

The three results constrain the same scalar minimax value after its outer
class-pair supremum. Thus

\[
m_{M1}\ge c\max\{q+AB+M,O,P\}
\ge \frac c3(q+AB+M+O+P).
\]

No priors, Bayes risks, or samples from different hard experiments are added.

### Positive thickening

For O, the unchanged hard family remains valid at budgets
`(a,epsilon;0,t)` with `0<epsilon<=sqrt(t(a wedge t))/8`. For P it remains
valid at `(0,s;b,epsilon)` with
`0<epsilon<=sqrt(s(b wedge s))/8`. These corollaries show the mechanisms are
not artifacts of a declared zero stochastic budget.

## Structural algebra

Let

\[
D=(a+s)(b+t),\quad
V=\min\{A,D,T_\mu,T_\pi\},\quad
W=\min\{T_\mu,T_\pi\}.
\]

The validated global algebra gives

\[
\frac15X\le V\le6X,
\qquad
\frac15X\le W\le24X.
\]

These comparisons explain why a simple public O/R route attains the full
rate and why the four-candidate source envelope has the same order. They are
algebraic lemmas, not the new information-theoretic mechanism. The mechanism
is certified by the two lower constructions and the independent branch
upper bounds; algebra only aligns their envelopes.

## Consequence hierarchy

1. `a<=t` gives `O=at`; `a>t` gives `O=t^2`.
2. `b<=s` gives `P=bs`; `b>s` gives `P=s^2`.
3. The source term `AB`, common-stochastic overlap `M`, and the two oriented
   terms can dominate on different parameter rays.
4. Public total-budget routing is rate-optimal when budgets are supplied;
   adaptation to unknown budgets is not included.

