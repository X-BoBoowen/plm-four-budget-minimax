# Frozen Q1 Model and Quantifiers

Freeze time: `2026-08-23T15:09:07.8106520+08:00`.

For a fixed public input
`Gamma=(G_mu,(g_mu,j),G_pi,(g_pi,j),a,s,b,t,n,B0,v_-,v_+,c_rad)`, each
enumeration is Borel and pointwise dense in its declared class.  `Gamma` is
M1-admissible when the envelopes are bounded by `B0`, the two represented
difference classes satisfy the declared all-radii localized-complexity bounds
at `s` and `t`, and the budget tuple lies in `[0,1]^4`.

`P(Gamma)` consists of iid PLM laws

`T=pi0(X)+u`, `E[u|X]=0`, `E[u^2|X]=v in [v_-,v_+]`,

`Y=beta T+mu0(X)+epsilon`, `E[epsilon|X,T]=0`,

with the frozen bounds, `dist_2(mu0,G_mu)<=a`, and
`dist_2(pi0,G_pi)<=b`.  The sample contains `2n` observations and is split
into two independent blocks of size `n`.

For fixed `Gamma`, a learner is a Borel map from the native sample product
space (and only the public inputs in `Gamma`) to `[-B0,B0]`.  It may not read
the true law, nuisances, approximation witnesses, risks, or realized nuisance
distances.  Define

`R_n(Gamma)=inf_{Borel delta_Gamma} sup_{P in P(Gamma)} E_P|delta_Gamma-beta(P)|`,

`R_n^pair(a,s,b,t)=sup_{Gamma in C_M1(a,s,b,t)} R_n(Gamma)`.

The order is `sup_Gamma inf_delta_Gamma sup_P`.  There is no measurable space
of all `Gamma` and no cross-`Gamma` joint measurability claim.  Constants may
depend on `(B0,v_-,v_+,c_rad)` but not on `n,a,s,b,t,Gamma` or `P`.
Budgets equal to zero are exact upper bounds: the corresponding approximation
distance or all-radii complexity must be zero; no division by a zero budget is
allowed.

This is the order of Gu--Yin--Cai--Fan (A.2): worst public class pair outside
the standard minimax problem, with the estimator tailored to the fixed pair.
It differs materially from Candidate-C0's untagged
`inf_delta sup_{P in union_Gamma P(Gamma)}` because that display chooses one
sample-only rule before the public pair.

