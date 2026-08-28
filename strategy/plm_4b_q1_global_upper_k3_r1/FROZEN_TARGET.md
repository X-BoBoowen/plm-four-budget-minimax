# K3-R1 Frozen Global Target

Status: `FROZEN — UPPER SIDE ONLY`

Define

```text
q=n^{-1/2}, x=a+s, y=b+t,
T_mu=ay+x^2,
T_pi=bx+y^2,
W=min(T_mu,T_pi),
X=(a+s^2)(b+t^2)
  +(s min t)^2
  +t(a min t)
  +s(b min s).
```

For every fixed legal public M1 class pair `Gamma`, the target is

```text
sup_{P in P(Gamma)} E_P|hat_beta_Gamma-beta(P)| <= C_reg(q+X),
```

for the estimator in `AUTHORITATIVE_ESTIMATOR.md`. It must then imply the frozen Q1 statement

```text
R_n^pair(a,s,b,t)
=sup_{Gamma in C_M1(a,s,b,t)}
  inf_{delta_Gamma Borel}
  sup_{P in P(Gamma)}E_P|delta_Gamma-beta(P)|
<=C_reg(q+X).
```

`C_reg` may depend only on the frozen regularity tuple. The target does not include a lower bound, matching characterization, variance embedding, novelty, or manuscript claim.

