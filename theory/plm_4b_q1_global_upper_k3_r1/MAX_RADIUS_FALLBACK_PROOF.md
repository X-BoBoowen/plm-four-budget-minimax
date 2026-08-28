# Authoritative Max-Radius Fallback Proof

Put

```text
delta=eta/C_rad>0,
h=h_n=sqrt(log(en)/n),
q=n^{-1/2}.
```

The zero fallback remains zero after clipping. Because the frozen target parameter lies in `[-3,3]`, its pointwise loss is at most `3`.

## Log-floor case

For all `n>=1`,

```text
log(en)=1+log n<=2sqrt(n),
h^2<=2q.
```

If `h>delta`, then `delta^2<h^2<=2q`, so

```text
3<6delta^{-2}q.
```

This covers either orientation and every small-`n` point satisfying the premise.

## O-unsafe non-log case

Assume

```text
x<=y,
C_rad(s vee h)>eta,
h<=delta.
```

Dividing the strict unsafe inequality by the positive `C_rad` gives `s vee h>delta`. Since `h<=delta`, necessarily

```text
s>delta.
```

This is the direct implication unique to the authoritative max radius.

- If `t>=s/2`, then `(s min t)^2>=s^2/4>delta^2/4`.
- If `t<s/2`, `a+s<=b+t` gives `b>=a+s-t>s/2`; hence `s(b min s)>s^2/2>delta^2/2`.

In both cases `X>delta^2/4`, so

```text
3<12delta^{-2}X.
```

## R-unsafe non-log case

Assume

```text
y<x,
C_rad(t vee h)>eta,
h<=delta.
```

Then `t vee h>delta` and therefore `t>delta`.

- If `s>=t/2`, `(s min t)^2>=t^2/4>delta^2/4`.
- If `s<t/2`, `b+t<a+s` gives `a>b+t-s>t/2`; hence `t(a min t)>t^2/2>delta^2/2`.

Again `3<12delta^{-2}X`.

## Uniform conclusion

The two cases `h>delta` and `h<=delta` are exhaustive. Every unsafe point therefore satisfies

```text
|hat_beta-beta(P)|<=3<=C_fb(q+X),
C_fb=12delta^{-2}.
```

The constant depends only on the frozen regularity tuple. No `delta/2` proof split, additive radius, modified selector, stronger assumption, or budget-dependent constant is used.

