# Testing Lower Bound

Both mixture priors are supported on legal laws for the same public Q1/M1
class pair.  Label 0 has target `beta_0=0`; label 1 has
`beta_1=Delta>0`.  For any Borel estimator `hat beta`, the standard
expected-absolute-loss testing inequality gives

`max_l E_(bar P_l^N)|hat beta-beta_l|`

`>=Delta/2 [1-TV(bar P_0^N,bar P_1^N)]`.

The mixture certificate has cross-label TV below `1/4`; consequently the
right side is greater than `3Delta/8`, and in particular it is at least the
frozen weaker constant `Delta/8`.  Taking the infimum over all estimators and
then using this legal subfamily preserves the authoritative Q1 minimax order.

Since

`Delta=m w^2/[1024(v+gamma^2)]`

`>=m w^2/[1024(v+m^2/16)]`,

the nonparametric branch satisfies

`R_n,rho^pair(a,s,b,t)`

`>=m w^2/[8192(v+m^2/16)]`.

No computational restriction appears.  No search non-hit, test pass, or
failure of a dictionary-scanning heuristic is used in this argument.
