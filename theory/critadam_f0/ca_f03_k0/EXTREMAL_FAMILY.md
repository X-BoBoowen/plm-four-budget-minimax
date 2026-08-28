# Clipped-Tangent Extremal Family

## Status

This is the Gate-A analytic certificate for the unique family frozen in
`KERNEL_PROTOCOL.md`. No endpoint smoothing or alternative family is used.

Fix `kappa>=10` and put

```text
M=sqrt(exp(2kappa)-1),  a=atan M.
```

Then `0<a<pi/2`, `tan a=M`, and

```text
cos a=1/sqrt(1+M^2)=exp(-kappa).
```

## Gate-A legality certificate

### 1. Full-domain finiteness

On `[-a,a]`, `cos x>=cos a=exp(-kappa)>0`; hence `-log cos x` is finite.
Outside that interval, `kappa+M(|x|-a)` is finite and affine on each ray.
Thus `f_kappa:R->R` is finite everywhere.

### 2. Lower bound and minimizer

For `|x|<=a`, `cos x<=1`, so `-log cos x>=0`, with equality exactly at
`x=0`. For `|x|>a`, `f_kappa(x)>=kappa>0`. Therefore

```text
f_*=0,  argmin f_kappa={0}.
```

### 3. Continuity and `C1`

At either endpoint,

```text
-log cos(+/-a)=kappa.
```

The inner derivative is `tan x`, while the outer derivatives are `+M` on
`(a,infinity)` and `-M` on `(-infinity,-a)`. Since
`tan(a)=M` and `tan(-a)=-M`, both the values and first derivatives agree at
the endpoints. Hence `f_kappa` is globally `C1` and its derivative is exactly
the frozen `g_kappa`.

### 4. Local absolute continuity of the gradient

On any compact interval, `g_kappa` is continuous and is `C1` on at most
three subintervals separated by `-a,a`. Its a.e. derivative is bounded on
that compact interval by `1+M^2`. A continuous, finitely piecewise-`C1`
function with integrable derivative and matching endpoint values is
absolutely continuous. Thus `g_kappa` is locally absolutely continuous.

### 5. A.e. Hessian and critical inequality

Away from `+/-a`,

```text
f_kappa''(x)=0,                    |x|>a,
f_kappa''(x)=sec(x)^2=1+tan(x)^2, |x|<a.
```

The classical second derivative may fail at the two endpoints, a null set.
For almost every `x`, therefore,

```text
|f_kappa''(x)| <= 1+|f_kappa'(x)|^2,
```

with equality throughout the open inner cell.

### 6. Endpoint derivative audit

The one-sided derivative values are

```text
g(-a-)=g(-a)=g(-a+)=-M,
g(a-)=g(a)=g(a+)=M.
```

There is no derivative jump or distributional impulse in `g`; only its a.e.
derivative changes from `0` to `sec^2` or conversely.

### 7. Exact gap and initial gradient

With `x_1=a`,

```text
f_kappa(x_1)-f_*= -log cos a = kappa,
|g_kappa(x_1)|=tan a=M=sqrt(exp(2kappa)-1).
```

### 8. Accuracy quantifier

For `kappa>=10`, `epsilon=1<=sqrt(kappa)=sqrt(L0 Delta)`. Together with
`L0=L2=d=1`, the instance lies in every relevant immutable `CA-F03`
quantifier domain.

## Extremality

For every `|x|<=a`,

```text
f_kappa(x)-f_*= -log cos x,
exp(2[f_kappa(x)-f_*])-1=sec(x)^2-1=tan(x)^2=|g_kappa(x)|^2.
```

Thus the family saturates `(GG)` throughout the complete tangent cell, not
only at `x_1`. On the outer rays the gradient is clipped at `M` while the
right side of `(GG)` increases, so the inequality is strict away from the
endpoints.

## Gate-A disposition

All ten PI-listed legality clauses pass. Gate A does not trigger the invalid-
family terminal.

