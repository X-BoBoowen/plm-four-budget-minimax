# Appendix-to-TAME HCS Bridge

## Lemma

Suppose the Appendix witness `G` satisfies

\[
\sup_{r\ge s}\frac{R_{n,\nu}(r;\partial G)}{3r}\le s
\]

and the TAME regularity constant `c_T` is chosen at least three. Define

\[
h_n=\sqrt{\log(en)/n},\qquad \bar s=4(s\vee h_n).
\]

Then `G in HCS(bar_s;n,nu)` in the TAME sense.

## Proof

First, `bar_s>sqrt(log(n)/n)` for every `n>=1`. For every `r>=bar_s`, one
also has `r>=s`, and hence

\[
\frac{R_{n,\nu}(r;\partial G)}{c_T r}
\le\frac{3s}{c_T}\le s\le\bar s.
\]

Thus `bar_s` belongs to the defining admissible set for the TAME critical
radius, up to an arbitrarily small strict-radius perturbation. Taking the
infimum gives `delta_stoc(G,n,nu)<=bar_s`. Boundedness is inherited from the
Appendix witness.

The treatment-class proof is identical after replacing `(G,s,bar_s)` by
`(G_pi,t,bar_t)`; no stochastic role is exchanged in the later R proof.

## Accounting

\[
\bar s^2\le16(s^2+h_n^2)\le16s^2+32q,
\]

and likewise for `bar_t`. Moreover,

\[
e^{-n\bar s^2}\le e^{-16\log(en)}=(en)^{-16},
\]

with the same bound for `bar_t`.

The frozen public error radii include the repaired reference radius. On O
cells, `a bar_s` is controlled by `ay+x^2+q`: if `h_n<=y`, use `a h_n<=ay`;
if `y<h_n`, use `a<=x<=y<h_n` and `a h_n<=h_n^2<=2q`. The `s` component is
absorbed by `x^2`. The R mirror is proved independently using `b<=y<x`.

No convexity, closure, star-shapedness, or entropy condition is introduced.

## Verdict

`HCS BRIDGE PASSES WITHOUT LINEAR LOGARITHMIC LEAKAGE`.

