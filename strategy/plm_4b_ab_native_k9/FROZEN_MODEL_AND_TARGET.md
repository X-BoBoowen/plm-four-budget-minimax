# Frozen Model and Target

Freeze time: `2026-08-23T21:05:35.0376517+08:00`.

Fix

`rho=(B0,v_-,v_+,c_rad)`, `B0>=3`, `0<v_-<B0^2`, `v_+>=v_-`,

and let the native sample contain `N=2n` iid tuples.  Every law satisfies

`T=pi(X)+u`, `E[u|X]=0`, `E[u^2|X]=v in [v_-,v_+]`,

`Y=beta T+mu(X)+epsilon`, `E[epsilon|X,T]=0`,

with all frozen authoritative envelopes.  Loss is expected absolute target
error and the estimator takes values in `[-B0,B0]`.

For a fixed public M1 instance `Gamma`,

`R_n(Gamma)=inf_{Borel delta_Gamma} sup_{P in P(Gamma)} E_P|delta_Gamma-beta(P)|`,

and

`R_n,rho^pair(a,s,b,t)=sup_{Gamma in C_M1,rho(a,s,b,t)} R_n(Gamma)`.

Thus the order is `sup_Gamma inf_delta_Gamma sup_P`; the learner sees the
native tuples and public instance only, never the law, label, true nuisances,
latent coordinate/sign, approximation witnesses, realized distances, or
risks.

The only frozen public pair is

`G_mu={0}`, `G_pi={0}`,

with the constant-zero evaluation repeated as a countable pointwise-dense
Borel enumeration.  Its two represented difference classes are `{0}` and
have exactly zero localized complexity at every radius.  It is the same
pair for every label, coordinate, sign, and all `s,t in [0,1]`.

## Target

Find an explicit `c_ab,rho>0`, depending only on `rho`, such that for every
`n>=1` and every budget tuple in `[0,1]^4`,

`R_n,rho^pair(a,s,b,t) >= c_ab,rho a b`.

Asymptotic, large-`n`, special-`s,t`, zero-variance, unequal-label-variance,
or stronger-regularity statements do not satisfy the target.
