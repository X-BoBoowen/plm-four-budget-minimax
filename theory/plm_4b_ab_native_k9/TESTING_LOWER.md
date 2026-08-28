# Expected-L1 Testing Lower

Fix the single public M1 instance from the hard-family certificate.  Both
finite mixtures are priors on laws in its same set `P(Gamma)`.  For every
Borel estimator `delta_Gamma`, the pointwise triangle inequality plus the
testing identity gives

`E_barP0 |delta_Gamma-0| + E_barP1 |delta_Gamma-Delta|`

`>=Delta[1-TV(bar P_0^N,bar P_1^N)]`.

Hence at least one mixture risk is at least half the right-hand side.  A
mixture average cannot exceed the supremum risk over its finite support, so

`sup_{P in P(Gamma)} E_P|delta_Gamma-beta(P)|`

`>=Delta/2[1-TV(bar P_0^N,bar P_1^N)]`.

Using `TV<1/4`, taking the infimum over all Borel rules tailored to this fixed
public pair, and only then using the outer supremum over public instances,

`R_n,rho^pair(a,s,b,t)>=3Delta/8`

`= [3m_rho/(8192v0)] ab`                                  (1)

throughout the nonparametric branch.

There is no `inf/sup` exchange.  The learner may know the public singleton
classes, budgets, `n`, `rho`, and covariate space; it does not know the
adversarial label or latent pair.  The argument already ranges over all
Borel learners, so no computational or oracle restriction is inserted.

Equation (1) is an expected-absolute-loss statement, not a probability-risk
or squared-loss statement.
