# Exact Rational Budget-Grid Summary

Arithmetic: exact rational fractions.

Grid:

- `m in {1,2,4,...,1024}`, `n=m^2`, `q=h=1/m`;
- `b,t,x` from zero and dyadic values through one, with an additional `x=2`;
- `y=b+t<x`;
- normalized stress quantities `r=max(t,q)`,
  `d=min{1,x+y+r}`;
- statistic
  `[bdq/r+dq^2/r]/[q+bx+y^2]`.

Legal tuples tested: `11022`.

Largest ratio: `8/7` at

`m=4, n=16, x=1/2, b=1/4, t=0, y=1/4, r=1/4, d=1`.

Here the cap is active, Z03 is `1/4`, Z05 is `1/4`, and the target is
`7/16`.  This finite result is not a proof or novelty signal.  The terminal
uses only the analytic uniform inequalities (A9)--(A10).
