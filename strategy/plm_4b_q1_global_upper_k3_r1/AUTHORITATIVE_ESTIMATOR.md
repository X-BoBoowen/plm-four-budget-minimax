# Authoritative Max-Radius Global Estimator

Status: `FROZEN — EXACT R3/O-K2/R-K1 INTERFACE`

For public `n>=1` and `(a,s,b,t) in [0,1]^4`, define

```text
q=n^{-1/2},
h_n=sqrt(log(en)/n),
x=a+s,
y=b+t,
bar_s=C_rad(s vee h_n),
bar_t=C_rad(t vee h_n).
```

`C_rad` and `eta` are the exact frozen R3 DAG nodes. The pre-clipped rule is

```text
if x<=y and bar_s<=eta: run the certified O estimator;
if y<x  and bar_t<=eta: run the certified R estimator;
otherwise:              return zero.
```

The final output is the scalar projection to `[-3,3]`. Ties `x=y` go to O; `bar_s=eta` and `bar_t=eta` are eligible. The rule uses only public inputs and frozen constants and is fixed before any law is selected.

The O program is exactly `strategy/plm_4b_q1_o_oracle_k2/FROZEN_O_ESTIMATOR.md`; the R program is exactly `strategy/plm_4b_q1_r_oracle_k1/FROZEN_R_ESTIMATOR.md`. No branch estimator is recopied or modified here.

Forbidden substitutes include `s+C_rad h_n`, `t+C_rad h_n`, `C_rad(s+h_n)`, or any expression merely equivalent up to constants.

