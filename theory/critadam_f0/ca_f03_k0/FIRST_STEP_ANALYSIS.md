# Exact First-Step Analysis

Fix `kappa>=10`, write `q=1+kappa`, and abbreviate `M=M_kappa`,
`a=a_kappa`. Bias correction gives

```text
mhat_1=M,  vhat_1=M^2,
delta_1=x_1-x_2=[1/(64q)] M/(M+1),
x_2=a-delta_1.
```

## Boundary-layer comparison

Put

```text
alpha=pi/2-a=atan(1/M).
```

The Riccati boundary layer has scale `alpha<1/M`. Hence

```text
delta_1/alpha
 > M^2/[64q(M+1)]
 > M/[128q]
 > exp(kappa)/[256q].
```

The last inequality uses `M=sqrt(exp(2kappa)-1)>exp(kappa)/2` for
`kappa>=10`. Thus the first displacement is exponentially larger than the
boundary-layer width, while remaining smaller than `1/(64q)` in parameter
space.

## No dangerous spatial overshoot

Since `M>512q` for `kappa>=10`, `a>atan(512q)` and
`delta_1<1/(64q)`. In particular

```text
pi/4 < x_2 < a < pi/2.
```

The first step stays inside the positive tangent cell and does not cross the
stationarity interval or the minimizer.

## Exact new gradient

The tangent subtraction identity gives

```text
g_kappa(x_2)
 = tan(a-delta_1)
 = [M-tan(delta_1)]/[1+M tan(delta_1)]
 = cot(alpha+delta_1).                              (FS)
```

This is an exact analytic expression and uses the inner branch.

## Uniform polynomial bounds

The inequality `atan(1/M)<1/M` and `M>512q` imply
`alpha<delta_1/4`. Therefore

```text
delta_1 < alpha+delta_1 < 5delta_1/4 < 1/2.
```

For `0<y<1/2`, `sin y<=y` and `cos y>=1-y^2/2>=7/8`, while
`cot y<1/y`. Applying these to `(FS)` and using `M>64` gives

```text
40q < g_kappa(x_2) < 65q.                          (FS-bound)
```

The initial gradient `M=Theta(exp(kappa))` is therefore compressed in one
step to `Theta(kappa)`. The step is dangerous relative to a local Riccati
radius but beneficial on this clipped-tangent geometry.

## Evidentiary boundary

`(FS-bound)` proves neither the later Adam trajectory nor the full-class
theorem. Momentum and the second-moment memory still retain the exponential
initial sample, so Gate C must control their complete decay and subsequent
motion.

