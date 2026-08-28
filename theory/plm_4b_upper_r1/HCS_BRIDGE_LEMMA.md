# Appendix-to-HCS Bridge Lemma

## Exact bridge

Suppose a witness `G` satisfies the Appendix condition

\[
\sup_{r\ge s}\frac{R_{n,\nu}(r;\partial G)}{3r}\le s
\]

and all members are bounded by `3`. Let the TAME regularity constant `c_T`
be any fixed constant at least `3`, and put

\[
h_n=\sqrt{\log n/n},\qquad \bar s=s\vee h_n.
\]

For every `eta>0`, `r_s=bar_s+eta` is strictly larger than `h_n`, is at
least `s`, and obeys

\[
\sup_{r\ge r_s}\frac{R_{n,\nu}(r;\partial G)}{c_T r}
\le \frac{3s}{c_T}\le s\le r_s.
\]

Taking the infimum over `eta` proves

\[
\delta^{stoc}(G,n,\nu)\le \bar s,
\]

so `G in HCS(bar_s;n,nu)`. The same proof gives
`G_pi in HCS(bar_t;n,nu)` with `bar_t=t vee h_n`.

No star-shapedness, convexity, or entropy estimate is added.

## Threshold accounting

The bridge itself adds `bar_s^2<=s^2+h_n^2`. For fixed large `n`,
`h_n^2=log n/n<=C n^-1/2=Cq`; the source HCS failure term is also
`exp(-n bar_s^2)<=1/n`.

The dangerous operation would be to use an opposite initial-fit bound
`b+t+h_n` in the O term `a delta_pi`, producing `a h_n`, or its R mirror.
The frozen eligibility rule was designed to avoid that:

- O is used only when `y=b+t>=K_edge h_n`; the ERM lemma at confidence
  `z proportional n y^2` gives `delta_pi<=K_fit y`;
- R is used only when `x=a+s>=K_edge h_n`; the all-initial error is bounded
  by `K_fit(x+y)`;
- if the easier/harder totals are below the edge threshold, `D=xy=O(h_n^2)`
  is already `O(q)`.

Thus the HCS bridge can be performed without a linear logarithmic leakage.

## Verdict

`HCS RADIUS BRIDGE PASSES CONDITIONALLY ON A MEASURABLE INITIAL-FIT INTERFACE`.

It does not cure the independently certified D-branch selection failure.

