# Common Reference Identity

Let `e=eta/A` and `d_u=Delta u/A`.  Averaging each raw law over the sign
`z` gives

`(P_0,+ + P_0,-)(u,r)/2=1/2(alpha_u+r xi_u e)`,

`(P_1,+ + P_1,-)(u,r)/2=1/2 alpha_u(1+r d_u)`.

These are atomwise equal exactly when

`Delta alpha_u u=xi_u eta`.

For `u=L`, substitution gives

`Delta [(v+gamma^2)/(2L^2)]L=[gamma/(2L)]eta`,

equivalently `Delta(v+gamma^2)=gamma eta`.  The `u=-L` identity is the same
after both sides change sign.  For `u=0`, both sides are separately zero
because `u=0` and `xi_0=0`; no division by `u` occurs.  The frozen definition
of `Delta` therefore proves equality on all six atoms.

The common reference is

`Q(u,r)=1/2(alpha_u+r xi_u eta/A)`

`       =1/2 alpha_u(1+r Delta u/A)`.

## Explicit positivity margin

On a side atom,

`|xi_u|/alpha_u=gamma L/(v+gamma^2)<=gamma L/v<w/16`,

and

`e=eta/A=w/(128B0)<=w/384`.

Hence

`|xi_u|e/alpha_u < w^2/6144 <=1/6144`.

It follows that every side reference atom satisfies

`Q(u,r)>=alpha_u(1-1/6144)/2>0`.

For the zero treatment atom, `xi_0=d_0=0`, so

`Q(0,r)=alpha_0/2>0`.

This is also an explicit denominator margin for all likelihood ratios below.
The identity is label-independent and exact; an incorrect `Delta` breaks it
atomwise, as the hostile test confirms.
