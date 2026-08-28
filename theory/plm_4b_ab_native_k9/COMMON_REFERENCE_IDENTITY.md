# Common-Reference Identity

## Atomwise core equality

For `tau=L`,

`alpha_tau tau=(v0+eta^2)/(2L)`, `xi_tau=eta/(2L)`.

The required equality is therefore

`Delta(v0+eta^2)=eta(kappa+gamma)`.

Using `Delta=2eta gamma/v0` and `kappa=gamma+Delta eta`,

`eta(kappa+gamma)=2eta gamma+Delta eta^2=Delta v0+Delta eta^2`.

The equality follows.  At `tau=-L`, both `alpha_tau tau` and `xi_tau` reverse
sign, so the same scalar identity proves the atom.  At `tau=0`, `xi_0=0` and
both sides of

`Delta alpha_tau tau=xi_tau(kappa+gamma)`

are separately zero.  No division by `tau` is used at the zero atom.

## One common reference

Let `D_tau,r=alpha_tau+r xi_tau c`, `c=gamma/A`.  The sign average of label 0
is `D_tau,r/2`.  For label 1 its sign-independent coefficient is

`alpha_tau+r(alpha_tau d_tau-xi_tau k)`.

The atomwise identity divided by `A` is

`alpha_tau d_tau=xi_tau(k+c)`.

Hence that coefficient is also `D_tau,r`, and both labels have the same
sign-averaged reference

`Q(tau,r)=1/2(alpha_tau+r xi_tau gamma/A)`.

## Strict positivity

At a side atom,

`(|xi_tau|/alpha_tau)c = eta L c/(v0+eta^2)`

`<= (eta L/v0)c < (b/16)c <=1/12288`.

Thus `D_tau,r>=(1-1/12288)alpha_tau>0`.  At `tau=0`, `xi_0=0` and
`D_0,r=alpha_0>0`.  Therefore `Q` is strictly positive on all six atoms,
with the convenient uniform denominator bound

`D_tau,r>=alpha_tau/2`.

The exact target separation remains

`Delta=m_rho ab/(1024v0)`.
