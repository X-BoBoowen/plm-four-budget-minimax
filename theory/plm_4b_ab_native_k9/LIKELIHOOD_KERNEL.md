# G1 Likelihood-Coefficient Kernel

Let `D=alpha+r xi c`; all atom subscripts are suppressed.  From the expanded
raw masses and the common reference `Q=D/2`,

`dP_0^z/dQ=1+z h_0`,

`h_0=(xi+r alpha c)/(alpha+r xi c)`,

and

`dP_1^z/dQ=1+z h_1`,

`h_1=[r alpha k-xi(1+r d_tau)]/(alpha+r xi c)`.

These formulas are derived from the six masses; they are not imported from
K6 or K7.

## Exact centering

Because `Qh_0=(xi+r alpha c)/2`, summing over `r` gives `xi` at each treatment
atom.  Since `sum_tau xi_tau=0`, `E_Q h_0=0`.

Similarly `Qh_1=[r alpha k-xi(1+r d_tau)]/2`; summing over `r` gives `-xi`,
and again `E_Q h_1=0`.

## Explicit denominator and energy bounds

Set `S=a^2+b^2`.  From the common-reference certificate,

`D>=alpha/2`.

At a side atom

`|xi|/alpha=eta L/(v0+eta^2)<=eta L/v0<b/16`,

and the ratio is zero at the middle atom.  Also

`c=gamma/A=a/(256B0)<=a/768`.

Therefore

`|h_0|<=2(b/16+a/768)=b/8+a/384`,

so

`K_0=E_Q h_0^2 <= b^2/32+a^2/73728 <= S/32`.

For label 1,

`k=kappa/A=c(1+2eta^2/v0)<=129c/128<2c`,

and for every atom

`|d_tau|=Delta|tau|/A<=2c eta L/v0<=cb/8<=c/8`.

Consequently

`|h_1|<=2[2c+(b/16)(1+c/8)]<=4c+b/4`,

where `1+c/8<2`.  Hence

`K_1=E_Q h_1^2 <=32c^2+b^2/8`

`<=a^2/18432+b^2/8<=S/8`.

Thus one explicit uniform choice is `C_rho=1/8` (in fact independent of
`rho`).  It is independent of `n,a,s,b,t,p,j,sigma`.  Since `S<=2`, both
energies are at most `1/4`, so the later `(1-K_l)^N` terms are legitimate.
