# Frozen Target

Status: `FROZEN — UPPER SIDE ONLY`

For

```text
q    = n^{-1/2},
x    = a+s,
y    = b+t,
T_mu = a y + x^2,
T_pi = b x + y^2,
W    = min(T_mu,T_pi),
X    = (a+s^2)(b+t^2)
       + (s min t)^2
       + t(a min t)
       + s(b min s),
```

the target is the frozen global expected-L1 upper bound

```text
R_n^pair(a,s,b,t) <= C_reg (q+X),
```

where

```text
R_n^pair(a,s,b,t)
= inf_{delta_Gamma Borel} sup_{P in P_Gamma}
    E_P |delta_Gamma(Z_1,...,Z_n)-beta(P)|
```

for each fixed public `Gamma=(a,s,b,t)`, followed by the Q1 outer supremum over legal `Gamma` when the Q1 statement is reported. The constant `C_reg` may depend only on the already frozen regularity tuple, including `C_rad` and `eta`, and not on `n`, `Gamma`, or `P`.

This target does not assert a lower bound, matching characterization, novelty, or a paper-ready theorem. The rate and loss are unchanged.

