# Frozen Model and Target

Freeze time: `2026-08-23T19:18:15.0821566+08:00`.

## Native Q1/M1 experiment

For a public M1 pair `Gamma`, the sample consists of `N=2n` iid observations
and

```text
T=pi(X)+u,       E[u|X]=0, E[u^2|X]=v in [v_-,v_+],
Y=beta T+mu(X)+epsilon,   E[epsilon|X,T]=0.
```

All frozen variables are bounded by `B0`. The learner knows `Gamma`, budgets,
`n`, and the regularity tuple, but not the law, latent coordinate/sign, label,
truths, or approximation witnesses. The minimax order is

```text
sup_Gamma inf_(Borel delta_Gamma) sup_(P in P(Gamma)) E|delta_Gamma-beta(P)|.
```

## Scope and target

Fix one arbitrary strict-interior tuple

```text
rho=(B0,v_-,v_+,c_rad),  B0>=3, 0<v_-<B0^2, v_+>=v_-.
```

The sole target is an all-`n`, all-budget constant `c_P,rho>0` such that

```text
R_n,rho^pair(a,s,b,t) >= c_P,rho s(b wedge s).
```

Constants may depend on `rho`, but not on `n,a,s,b,t,Gamma`, or the law.
The P theorem alone would not certify any other lower component or the
interior four-budget formula.

## Preserved state

Formal progress is `60%`. The interior formula remains `VIABLE BUT UNPROVED`;
valid P lower and submission-ready candidate counts remain zero until a
terminal certificate passes. Candidate-C0/master stay quarantined and
byte-identical. K3-R1 remains the controlling upper.

