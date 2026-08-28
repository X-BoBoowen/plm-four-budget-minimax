# G1: Likelihood-Coefficient Kernel

For a fixed Walsh sign value `z`, write

`dP_l,z/dQ=1+z h_l`.

Expanding the raw masses against the common reference gives, without an
asymptotic approximation,

`h_0(u,r)=(xi_u+r alpha_u e)/(alpha_u+r xi_u e)`,

`h_1(u,r)=xi_u/alpha_u`.

The common-reference margin makes every denominator positive.  Centering is
exact because

`sum_(u,r) Q(u,r)h_l(u,r)`

`=sum_(u,r)[P_l,+(u,r)-P_l,-(u,r)]/2=0`.

Define `K_l=sum_(u,r)Q h_l^2`.  The exact six-atom expressions are

`K_0=sum_u sum_(r=+-1) (xi_u+r alpha_u e)^2/[2(alpha_u+r xi_u e)]`,

`K_1=sum_u xi_u^2/alpha_u=gamma^2/(v+gamma^2)`.

Equivalently, summing the two response signs in `K_0` yields

`K_0=sum_u alpha_u[xi_u^2+alpha_u^2 e^2-2xi_u^2e^2]`

`                 /(alpha_u^2-xi_u^2e^2)`.

## Uniform bounds

The reference audit gives `|xi_u|/alpha_u<=w/16` (zero at `u=0`) and
`e<=w/384`.  Therefore

`|h_0(u,r)|`

`<2(|xi_u|/alpha_u+e)`

`<=2w(1/16+1/384)=25w/192`.

Since `Q` is a probability law,

`K_0<625w^2/36864<w^2/9`.

For label 1,

`K_1<=gamma^2/v=m^2w^2/(16v)`.

Because `m<=v/(4B0)` and `v<B0^2`, `m^2/v<1/16`, whence

`K_1<w^2/256`.

These are the frozen bounds; no empirical or floating-point estimate enters
them.
