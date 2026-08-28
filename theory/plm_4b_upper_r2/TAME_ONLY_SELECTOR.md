# TAME-Only Selector Theorem

## Theorem

Let `x=a+s`, `y=b+t`,

\[
T_\mu=ay+x^2,\qquad T_\pi=bx+y^2,
\qquad W=\min\{T_\mu,T_\pi\}.
\]

The frozen public rule

- chooses O if `x<=y`, and
- chooses R if `y<x`

has deterministic target `T_sel` satisfying

\[
\boxed{T_{sel}\le2W}.
\tag{1}
\]

## O cell

If `x<=y`, then `a<=x`, so

\[
T_\mu=ay+x^2\le xy+xy=2xy.
\]

On the other hand, `T_pi=bx+y^2>=y^2>=xy`. Hence

\[
T_\mu\le2T_\pi,
\]

which gives `T_mu<=2 min(T_mu,T_pi)`.

## R cell

If `y<x`, then `b<=y`, so

\[
T_\pi=bx+y^2\le xy+xy=2xy.
\]

Also `T_mu=ay+x^2>=x^2>xy`, and therefore

\[
T_\pi\le2T_\mu.
\]

This gives `T_pi<=2 min(T_mu,T_pi)`.

## Combined algebra

The frozen redundancy lemma gives `(1/5)X<=W<=24X`, so

\[
T_{sel}\le2W\le48X.
\]

The theorem uses no realized fit error, near-best approximant, candidate
output, or source probability event. Ties are assigned to O exactly as
frozen.

## Verdict

`TAME-ONLY SELECTOR PASSES GATE 4`.

