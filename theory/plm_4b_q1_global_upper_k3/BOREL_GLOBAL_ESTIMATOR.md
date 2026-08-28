# Borel Global Estimator

## Verdict

For every fixed public Q1/M1 class pair `Gamma=(a,s,b,t)` and sample size `n`, the frozen four-cell estimator is a Borel function of the sample and is fixed before the supremum over data-generating laws.

## Construction

Write `Z^n=(Z_1,...,Z_n)`. The certified branch packages supply Borel maps

```text
f_O,Gamma : Z^n -> R,
f_R,Gamma : Z^n -> R.
```

For the O branch this is the content of the independently certified Borel normalization/pivot/selector interface; its largest-magnitude pivot and first-within-tolerance rule include a Borel all-zero fallback. The R certificate supplies its frozen M1 Borel estimator. Neither map is redefined here.

Define the public indicators

```text
I_O = 1{x<=y, bar_s<=eta},
I_R = 1{y<x, bar_t<=eta}.
```

They are constants as functions of `Z^n`: their inputs are only `n,a,s,b,t,C_rad,eta`. The partition proof shows `I_O I_R=0`. Therefore the pre-clipped estimator is the Borel map

```text
g_Gamma(Z^n)=I_O f_O,Gamma(Z^n)+I_R f_R,Gamma(Z^n),
```

where the value is zero when both indicators vanish. The scalar projection `Pi_[-3,3](u)=max(-3,min(3,u))` is continuous. Hence

```text
hat_beta_Gamma = Pi_[-3,3] o g_Gamma
```

is Borel.

## Exact information ledger

| Item | Used by selector? | Status |
|---|---:|---|
| `n,a,s,b,t` | yes | public before sampling |
| `C_rad,eta` | yes | frozen regularity constants |
| `x,y,bar_s,bar_t` | yes | deterministic public transforms |
| sample `Z^n` | only inside selected certified branch | observed input |
| true nuisance functions | no | unavailable |
| realized fit error | no | unavailable at selection |
| denominator quality | no | not tested post data |
| branch output or empirical risk | no | no candidate comparison |
| unknown law `P` | no | selected after estimator fixation only in analysis |

For every fixed `Gamma`, this map is constructed before `P` is chosen in `sup_{P in P(Gamma)}`. Q1 permits a separate estimator for each public `Gamma`; no jointly measurable encoding across `Gamma` is required or claimed.

## Clipping

The frozen model has `beta(P) in [-3,3]`. Projection onto this interval is nonexpansive relative to every such target:

```text
|Pi_[-3,3](u)-beta(P)| <= |u-beta(P)|.
```

Thus final clipping preserves every imported safe-branch risk bound and fixes the fallback loss at at most `3`.

