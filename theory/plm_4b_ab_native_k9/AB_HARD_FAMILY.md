# Frozen `ab` Hard Family

## Finite covariate dictionary

In the nonparametric branch let

`p=ceil exp(64N(a^2+b^2))`, `D=ceil(log2(p+1))`.

On the uniform finite space `{-1,+1}^D`, there are `2^D-1>=p`
nonconstant Walsh characters.  Select `phi_1,...,phi_p`.  They are measurable,
take values in `{-1,+1}`, have mean zero, and satisfy
`E phi_j phi_j'=1{j=j'}`.  This proves the finite reduction; no grid or
continuous optimization is called exact.

For every latent pair `(j,sigma)` put `z=sigma phi_j`.  The public instance is
fixed first and contains only `G_mu=G_pi={0}`.  The adversary may then choose
one of the following legal laws:

| label | target | propensity truth | outcome nuisance truth |
|---|---:|---:|---:|
| 0 | `0` | `z eta` | `z gamma` |
| 1 | `Delta` | `-z eta` | `z kappa` |

Treatment uses the frozen three-point channel with the displayed propensity
mean.  Given `(X,T=tau)`, outcome `Y=A R`, `R in {-1,+1}`, has probability

`P(R=r|X,T=tau)=1/2[1+r(beta_l tau+mu_l(X))/A]`.

The latent dictionary indexes adversarial truths.  It is not a public class,
learner input, label oracle, or hidden optimization oracle.  The lower prior
is uniform over the finite `2p` pairs only after the public singleton instance
has been fixed.

Target separation is exactly

`|beta_1-beta_0|=Delta=2eta gamma/v0=m_rho ab/(1024v0)`.

This is a candidate testing separation until the divergence and Le Cam gates
are discharged.
