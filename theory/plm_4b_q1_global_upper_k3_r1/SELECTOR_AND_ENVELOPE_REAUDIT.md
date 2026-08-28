# Selector and `V/W/X` Reaudit

## Independence from public radius

The selector algebra uses only `x=a+s`, `y=b+t`, the orientation `x<=y` versus `y<x`, and nonnegative budgets. The `V/W/X` proof uses only polynomial budget inequalities and the same orientation. Neither proof contains `bar_s`, `bar_t`, `h_n`, `eta`, `C_rad`, a safe predicate, or a branch theorem. The original K3 radius drift therefore does not enter these lemmas.

## Selected envelope

If `x<=y`, then `a<=x`, so `ay<=xy` and `x^2<=xy`; hence `T_mu<=2xy`. Also `T_pi>=y^2>=xy`, giving `T_mu<=2T_pi`.

If `y<x`, then `b<=y`, so `bx<=xy` and `y^2<=xy`; hence `T_pi<=2xy`. Also `T_mu>=x^2>=xy`, giving `T_pi<=2T_mu`.

Thus, on whichever safe orientation is selected,

```text
T_selected<=2W,
W=min(T_mu,T_pi).
```

No division occurs; `x=y=0`, `x=0`, and `y=0` are included.

## `V/W`

Let

```text
A=a+s^2, D=xy,
V=min(A,D,T_mu,T_pi).
```

Clearly `V<=W`. If an attaining candidate is `T_mu` or `T_pi`, then `W=V`; if it is `D`, the preceding selector inequality gives `W<=2D`; if it is `A`, then

```text
ay<=2a<=2A,
x^2<=(a+s)^2<=2a^2+2s^2<=2A,
```

so `W<=T_mu<=4A`. Hence `V<=W<=4V`, including tied minima and `V=0`.

## `V/X`

Write

```text
B=b+t^2, M=(s min t)^2,
O=t(a min t), P=s(b min s),
X=AB+M+O+P.
```

The four candidate checks are unchanged and direct:

```text
X<=5A,
X<=4D,
X<=5T_mu,
X<=5T_pi.
```

Therefore `X/5<=V`. For the reverse direction, the six exhaustive regimes

```text
(a>=t,b<=s), (a<=t,b>=s),
(a>=t,b>=s,a>=b), (a>=t,b>=s,a<=b),
(a<=t,b<=s,s<=t), (a<=t,b<=s,t<=s)
```

respectively exhibit `T_pi,T_mu,T_pi,T_mu,T_mu,T_pi` bounded by `6X`. Thus `V<=6X`.

## Conclusion

```text
V<=W<=4V<=24X,
T_selected<=2W<=48X.
```

All zero-budget and multiple-minimum cases use weak polynomial inequalities, so no ratio or hidden radius condition is present.

