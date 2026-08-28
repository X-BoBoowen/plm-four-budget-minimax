# Public Selector Algebra

Recall

```text
x=a+s, y=b+t,
T_mu=ay+x^2, T_pi=bx+y^2,
W=min(T_mu,T_pi).
```

All quantities are nonnegative. The proof never divides by `x`, `y`, or an envelope.

## O side: `x<=y`

Because `a<=x`,

```text
ay<=xy.
```

Because `0<=x<=y`, `x^2<=xy`. Hence

```text
T_mu=ay+x^2<=2xy.
```

Also `T_pi=bx+y^2>=y^2>=xy`. Therefore

```text
T_mu<=2T_pi.
```

This includes `x=y`, `x=0`, and `y=0`. In the last two simultaneous-zero case, both envelopes equal zero.

## R side: `y<x`

Because `b<=y`, `bx<=xy`; because `y<x`, `y^2<xy` unless `y=0`, where the weak inequality still holds. Thus

```text
T_pi=bx+y^2<=2xy.
```

Meanwhile `T_mu>=x^2>=xy` (strict when `y<x` and `y>0`, but strictness is unnecessary). Consequently

```text
T_pi<=2T_mu.
```

This includes `y=0`; then `T_pi=0` and the claim is immediate.

## Selected envelope

On an O-safe cell the selected envelope is `T_mu`; on an R-safe cell it is `T_pi`. In either case,

```text
T_selected <= 2 min(T_mu,T_pi)=2W.
```

The conclusion is purely public algebra and does not compare empirical candidate risks or outputs.

