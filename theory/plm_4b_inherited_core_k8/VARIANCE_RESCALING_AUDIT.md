# Exact-Variance and Rescaling Audit

## Source/current mismatch

The source family requires, for each law,
\[
\operatorname{Var}(T-\pi(X)\mid X)\equiv v\ge 1/3,
\qquad |v|\le3,
\]
but Theorem A.1 does not state that all hard labels use the same `v`. The
current model fixes an arbitrary strict-interior tuple
`0<v_-<B0^2` and requires each label to have its variance in the same public
interval `[v_-,v_+]`; K8's transfer gate additionally requires one identical
variance across labels.

The source statement therefore ranges over a larger union of variance models.
A lower over that union does not imply a lower for a fixed interval or a
singleton variance.

## Complete symbolic scaling ledger

For constants `c,d` with `c!=0`, define
\[
T'=cT,\qquad Y'=dY.
\]
Then the PLM parameters transform exactly as
\[
\pi'=c\pi,\quad u'=cu,\quad
\mu'=d\mu,\quad\epsilon'=d\epsilon,\quad
\beta'=(d/c)\beta.
\]
Consequently:

- residual variance becomes `c^2 v` in each label;
- propensity approximation/stochastic budgets become `|c|b,|c|t` for
  linearly scaled classes;
- outcome budgets become `|d|a,|d|s`;
- an `ab` target scale becomes
  `|d/c| ab = (a'b')/(|c|^2)`;
- an `M` target scale becomes
  `|d/c| min(s,t)^2`, which is not a constant multiple of
  `min(|d|s,|c|t)^2` uniformly over all budgets unless additional relations
  on `c,d` are fixed;
- `|T'|<=3|c|`, `|Y'|<=3|d|`, and analogous nuisance/noise envelopes must fit
  the current `B0`;
- bijective deterministic scaling preserves statistical divergences only
  after the full source laws and supports are specified;
- zero and unit budget endpoints may leave `[0,1]` unless scales and source
  amplitudes are chosen tuple by tuple.

## Verdict

These identities show what a transfer proof must check; they do not supply
one. Without raw labels, supports, exact source variance, and budget
certificates, no `c,d` can be certified. “Routine scaling” is therefore
false as a completed claim and remains only a possible future proof route.

