# Branch Selection Lemma and Exact Fatal Counterexample

## Algebra that does pass

Let `x=a+s` and `y=b+t`.

- If `x<=y`, then

  \[
  T_\mu=ay+x^2\le xy+x^2\le2xy,
  \]

  while `T_pi=bx+y^2>=y^2>=xy`. Hence
  `T_mu<=2 min(T_mu,T_pi)`.
- If `y<x`, then

  \[
  T_\pi=bx+y^2\le xy+y^2\le2xy,
  \]

  while `T_mu=ay+x^2>=x^2>=xy`. Hence
  `T_pi<=2 min(T_mu,T_pi)`.

Thus the usual total-error O/R choice is a valid constant-factor selector
*between the two TAME envelopes*.

## Exact counterexample to the frozen four-candidate rule

For every sufficiently large `n`, set

\[
r_n=n^{-1/4},\qquad (a,s,b,t)=(r_n,0,1/2,0).
\]

Let `X` have the required uniform law and be independent of everything else.
Use singleton public classes and witnesses

\[
F_\mu=G_\mu=\{0\},\qquad
F_\pi=\{1\},\qquad G_\pi=\{4/3\}.
\]

Both difference classes are zero. Therefore
`F_mu in H_n(r_n,0)` and `F_pi in H_n(1/2,0)`; the propensity approximation
distance is exactly `1/3<=1/2`.

Define the PLM law by

\[
\beta_0=1,\quad \mu_0=0,\quad \pi_0=1,\quad
P(T=0)=1/4,\quad P(T=4/3)=3/4,\quad Y=T.
\]

Then `u=T-1` has conditional mean zero and variance `1/3`; `epsilon=0`;
all source bounds hold; and `|T| vee |Y|<=4/3<3`.

The unique second-split treatment ERM is `hat_pi=4/3`, and `hat_mu=0`. For
every inference observation,

\[
T_i(T_i-4/3)=0.
\]

Therefore the frozen D numerator and untruncated denominator are both exactly
zero. The frozen lower denominator truncation makes its output exactly zero,
and final clipping leaves it zero. Its absolute coefficient error is exactly
one for every sample.

## Why D is selected

The frozen deterministic scores are

\[
S_A=r_n,\quad S_D=r_n/2,
\quad S_O=r_n/2+r_n^2,
\quad S_R=r_n/2+1/4.
\]

O is eligible for large `n`, but D is the unique score minimizer. Hence the
frozen estimator always runs D.

Meanwhile

\[
L_\star=q+(a+s^2)(b+t^2)=n^{-1/2}+\tfrac12 n^{-1/4}\to0.
\]

No universal constant can make the frozen estimator's risk `1` at most
`C L_star` on this sequence.

## Interpretation

This counterexample does **not** disprove the minimax upper theorem. On this
cell A has score only twice D and is the safe procedure. A deterministic
safety threshold excluding D when the propensity total is not small could
repair the selector up to constants. That would change the frozen branch
rule after observing a result and is prohibited in R1.

## Gate verdict

`G4 FAILS BY AN EXACT RATIONAL SINGLETON-CLASS COUNTEREXAMPLE`.

The failure is caused by taking the exact budget-envelope minimum without a
pre-registered denominator-safety eligibility condition for D. It is not a
search non-hit, solver failure, or asymptotic approximation.

