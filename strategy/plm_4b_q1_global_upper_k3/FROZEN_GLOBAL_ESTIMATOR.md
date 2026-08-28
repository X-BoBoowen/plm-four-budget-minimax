# Frozen Global Estimator

Status: `FROZEN — NO ESTIMATOR DRIFT`

For public inputs `n>=1` and `(a,s,b,t) in [0,1]^4`, define

```text
q = n^{-1/2},             h = sqrt(log(e n)/n),
x = a+s,                  y = b+t,
bar_s = s + C_rad h,      bar_t = t + C_rad h.
```

The constants `C_rad>0` and `eta>0` are exactly the previously frozen regularity constants. They are not selected from data and are not retuned in this round.

Let `hat_beta_O` be the independently certified O-branch estimator and `hat_beta_R` the independently certified R-branch estimator, with their original definitions unchanged. The pre-clipped public rule is

```text
if x <= y and bar_s <= eta: use hat_beta_O;
if y <  x and bar_t <= eta: use hat_beta_R;
otherwise:                  return 0.
```

The final estimator is

```text
hat_beta^G = clip_{[-3,3]}(pre-clipped output).
```

Conventions are frozen as follows:

- `x=y` belongs to the O side;
- `bar_s=eta` and `bar_t=eta` are safe equalities;
- the fallback value is exactly zero;
- the output clipping interval is exactly `[-3,3]`;
- selection uses only the public tuple and fixed constants;
- no unknown distributional or nuisance quantity enters selection.

The estimator may be constructed separately for each public `Gamma=(a,s,b,t)` as required by the frozen Q1 quantifier order. No cross-`Gamma` coding device is introduced.

