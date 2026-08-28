# Dual Stochastic-Budget Certificate

## Cardinality exponent

On the nonparametric branch let `x=64Nw^2`.  Since `x>=0`,

`p=ceil(e^x)<=2e^x`.

Therefore

`log(32p^2)<=log(128)+2x=log(128)+256nw^2`.

The branch assumptions imply `nw^2>=sqrt(n)>=4`, and
`log(128)<5<2nw^2`.  Hence, strictly,

`log(32p^2)<258nw^2`.

## Outcome class

`|G_mu|=2p+1`.  Its difference class has at most `(2p+1)^2<8p^2`
elements and global `L2(P_X)` envelope at most `2eta`.  For any localization
radius `r'`, Massart's finite-class inequality and the preceding, deliberately
looser `log(32p^2)` bound give

`R_n,PX(r'; partial G_mu)`

`<=2eta sqrt(2 log(32p^2)/n)`

`<2eta sqrt(516) w <46 eta w=23w^2/128`.

Thus for every `r'>=s>0`,

`R_n,PX(r';partial G_mu)/(3r')`

`<=23w^2/(384s)<=23s/384<s`,

where `w<=s` was used only in the last step.

## Propensity class

Likewise `|G_pi|=2p`, its difference class has at most `4p^2` elements,
and its global `L2` envelope is at most `2gamma`.  Therefore

`R_n,PX(r';partial G_pi)<46 gamma w=(23m/2)w^2`.

For every `r'>=t>0`,

`R_n,PX(r';partial G_pi)/(3r')`

`<=23m w^2/(6t)<=23t/384<t`,

using `w<=t` and `m<=1/64`.

## Zero boundary

If `w=0`, then `gamma=eta=Delta=0`.  Both displayed truth classes collapse
to the zero function after duplicate removal, both difference classes are
`{0}`, and both local-complexity ratios are exactly zero.  No division by
`s` or `t` is used on that branch.
