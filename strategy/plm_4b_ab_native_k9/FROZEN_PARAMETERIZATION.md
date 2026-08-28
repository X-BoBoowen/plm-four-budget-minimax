# Frozen Parameterization

Freeze time: `2026-08-23T21:05:35.0376517+08:00`.

Put

`v0=v_-`,

`m_rho=min{1/64, v0/(4B0), (B0-sqrt(v0))/4}`,

`L_rho=sqrt(v0)+2m_rho`.

For `|m|<=m_rho`, `T in {-L_rho,0,L_rho}` has

`p_+(m)=(v0+m^2+L_rho m)/(2L_rho^2)`,

`p_-(m)=(v0+m^2-L_rho m)/(2L_rho^2)`,

`p_0(m)=1-(v0+m^2)/L_rho^2`.

## Nonparametric branch

The branch is exactly

`n>=16`, `a^2+b^2>=q=n^(-1/2)`, `ab>0`, `N=2n`, `A=B0/2`,

`eta=(m_rho/4)b`, `gamma=a/512`,

`Delta=2 eta gamma/v0=m_rho ab/(1024v0)`,

`kappa=gamma+Delta eta`,

`p=ceil(exp(64N(a^2+b^2)))`.

Let `D=ceil(log2(p+1))`, take the uniform dyadic space
`X in {-1,+1}^D`, choose the first `p` nonconstant orthonormal Walsh
characters `phi_1,...,phi_p`, and index the finite latent dictionary by
`(j,sigma) in {1,...,p} x {-1,+1}`.  Write
`z(X)=sigma phi_j(X) in {-1,+1}`.

The two labels are fixed as follows:

| label | beta | pi(X) | mu(X) |
|---|---:|---:|---:|
| 0 | `0` | `z eta` | `z gamma` |
| 1 | `Delta` | `-z eta` | `z kappa` |

Conditional on `X,T=tau`, let `R=Y/A in {-1,+1}` with

`Pr(R=r|X,T=tau)=1/2[1+r(beta_l tau+mu_l(X))/A]`.

No constant, support point, alphabet, label, covariate dictionary, public
class, exponent, or branch threshold may be retuned after observation.
