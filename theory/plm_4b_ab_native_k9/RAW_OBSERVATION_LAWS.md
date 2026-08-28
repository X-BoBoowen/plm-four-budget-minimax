# Raw Observation Laws

For each treatment atom write

`p_tau(z eta)=alpha_tau+z xi_tau`.

The coefficients are

| `tau` | `alpha_tau` | `xi_tau` |
|---|---:|---:|
| `L` | `(v0+eta^2)/(2L^2)` | `eta/(2L)` |
| `0` | `1-(v0+eta^2)/L^2` | `0` |
| `-L` | `(v0+eta^2)/(2L^2)` | `-eta/(2L)` |

Put `c=gamma/A`, `k=kappa/A`, and `d_tau=Delta tau/A`.  Conditional on a
fixed covariate value with latent sign `z`, the six raw masses are:

`P_0^z(tau,r)=1/2(alpha_tau+z xi_tau)(1+r z c)`,

`P_1^z(tau,r)=1/2(alpha_tau-z xi_tau)(1+r(d_tau+z k))`.

Expanding, define

`D_tau,r=alpha_tau+r xi_tau c`,

`H_0,tau,r=xi_tau+r alpha_tau c`,

`H_1,tau,r=r alpha_tau k-xi_tau(1+r d_tau)`.

Then

`P_0^z=1/2[D_tau,r+z H_0,tau,r]`.

For label 1, the constant coefficient before using the core identity is

`alpha_tau(1+r d_tau)-r xi_tau k`.

The atomwise equality proved separately in `COMMON_REFERENCE_IDENTITY.md`
turns it into `D_tau,r`, yielding

`P_1^z=1/2[D_tau,r+z H_1,tau,r]`.

Summing either raw law over all six atoms gives one because it was built from
a normalized treatment channel and normalized conditional outcome channel.
Strict positivity follows from the channel and outcome-envelope certificate,
not from normalization alone.
