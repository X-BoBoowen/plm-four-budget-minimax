# Unsafe-Cell Zero-Fallback Proof

Let

```text
h=sqrt(log(en)/n), delta=eta/C_rad>0, q=n^{-1/2}.
```

The fallback returns zero and clipping leaves it zero. Since the frozen parameter range has `beta(P) in [-3,3]`, its pointwise loss is at most `3`.

## Log-floor case

For `n>=1`, `log(en)=1+log n<=2 sqrt(n)`. Indeed, `log n<=sqrt(n)` because `u-log(u^2)=u-2log u` has minimum at `u=2` and that minimum is positive. Hence

```text
h^2=log(en)/n <= 2/sqrt(n)=2q.
```

If `h>delta`, then `delta^2<h^2<=2q`, so

```text
3 < 6 delta^{-2} q <= 6 delta^{-2}(q+X).
```

This pays for either unsafe cell and includes every small-`n` situation satisfying the premise.

## O-unsafe, non-log case

Assume

```text
x<=y, bar_s=s+C_rad h>eta, h<=delta.
```

The often suggested shortcut `s>delta` is false: the premises give only `s>eta-C_rad h`. The target nevertheless follows without changing the estimator, its threshold, or the theorem assumptions. Split the already frozen cell once more for analysis only.

If `delta/2<h<=delta`, then `h^2>delta^2/4` and `h^2<=2q`, hence

```text
q>delta^2/8,
3<24 delta^{-2}q.
```

If `h<=delta/2`, then `C_rad h<=eta/2`; the strict unsafe inequality gives

```text
s>eta/2=:rho.
```

Now split on the other budget. If `t>=s/2`, then

```text
(s min t)^2 >= s^2/4 > rho^2/4.
```

If `t<s/2`, the public ordering `a+s<=b+t` gives

```text
b>=a+s-t>s/2,
s(b min s)>s^2/2>rho^2/2.
```

Thus in both subcases `X>rho^2/4=eta^2/16`, and

```text
3<48 eta^{-2}X.
```

## R-unsafe, non-log case

The same invalid shortcut would assert `t>delta`; again it is unnecessary. From

```text
y<x, bar_t=t+C_rad h>eta, h<=delta=eta/C_rad
```

one obtains `t>eta-C_rad h`. If `delta/2<h<=delta`, the same log calculation gives `3<24 delta^{-2}q`. If `h<=delta/2`, then `t>eta/2=rho`. For `s>=t/2`,

```text
(s min t)^2>=t^2/4>rho^2/4.
```

For `s<t/2`, `b+t<a+s` implies `a>b+t-s>t/2`, and hence

```text
t(a min t)>t^2/2>rho^2/2.
```

Again `3<48 eta^{-2}X`.

## Uniform consequence

The cases `h>delta`, `delta/2<h<=delta`, and `h<=delta/2` are exhaustive. Both O-unsafe and R-unsafe therefore satisfy

```text
3 <= C_fb(q+X),
C_fb=max(24 delta^{-2},48 eta^{-2}).
```

`C_fb` depends only on the frozen regularity tuple. The extra split is solely a proof partition inside an already frozen unsafe cell; it does not retune `eta`, `C_rad`, the selector, or either branch. Strict unsafe inequalities make the displayed intermediate inequalities strict, while the final weak bound is valid.
