# One-Dimensional Gradient-Gap Audit

## Statement with exact assumptions

Let `f:R->R` be finite, `C1`, and lower bounded, with
`f_*=inf_R f>-infinity`. Let `g=f'` be locally absolutely continuous and
suppose for fixed `L0,L2>0`

```text
|g'(x)|<=L0+L2|g(x)|^2
```

for almost every `x`. Then for every `x in R`,

```text
|g(x)|^2 <= (L0/L2)
  [exp(2L2(f(x)-f_*))-1].                         (GG)
```

The positivity of both constants is material to this displayed form. The
ordinary-smooth face `L2=0` has the separate limit
`|g(x)|^2<=2L0(f(x)-f_*)`. No claim for the singular `L0=0` face is needed
by K0.

## Proof without a monotonic-gradient assumption

Define the even nonnegative function

```text
Phi(u)=[1/(2L2)]log(1+L2u^2/L0).
```

Since `g` is locally absolutely continuous, so is `Phi(g)`, and almost
everywhere

```text
|(Phi(g))'|
 = |g g'|/(L0+L2g^2)
 <= |g|.                                          (1)
```

Fix `x`.

### Case `g(x)>0`

Let `(alpha,beta)` be the connected component of the open set `{g>0}` that
contains `x`. On `(alpha,x)`, inequality (1) gives

```text
(Phi(g))'<=g=f'.
```

If `alpha` is finite, continuity gives `g(alpha)=0`, hence

```text
Phi(g(x))<=f(x)-f(alpha)<=f(x)-f_*.
```

If `alpha=-infinity`, then `f` is increasing on the component and is lower
bounded. Consequently

```text
Integral[-infinity,x] g(s) ds
 = f(x)-lim_{y->-infinity}f(y)<infinity.
```

A continuous positive integrable function admits a sequence
`y_n->-infinity` with `g(y_n)->0`; otherwise its integral would diverge.
Integrating (1) from `y_n` to `x` and passing to the limit gives the same
bound. The gradient need not be monotone on the component.

### Case `g(x)<0`

Use the connected component of `{g<0}` and move to its right endpoint. On
that component `-g=-f'>0`. A finite endpoint has gradient zero. At an
infinite endpoint, lower boundedness makes `-g` integrable and again supplies
a sequence on which `g` tends to zero. Integrating
`|(Phi(g))'|<=-g` yields

```text
Phi(g(x))<=f(x)-f_*.
```

### Case `g(x)=0`

The assertion is immediate.

Exponentiating `Phi(g(x))<=f(x)-f_*` proves `(GG)`.

## Completeness and pathology audit

- **Nonmonotone gradient:** allowed; the proof uses only the sign component,
  not monotonicity of `g`.
- **No critical point:** allowed. If the relevant sign component is an
  unbounded ray, integrability supplies a sequence with gradient tending to
  zero.
- **Incomplete normalized or ordinary gradient flow:** irrelevant; no ODE is
  invoked.
- **Nonattained infimum:** allowed; only `f_*` and the sign-component limit
  are used.
- **A.e. Hessian:** sufficient because local absolute continuity supplies the
  chain rule and fundamental theorem.
- **Higher dimensions:** not claimed here. K0 asked for the one-dimensional
  inequality; the sign-component proof has no direct multidimensional
  analogue without a separate curve argument.

## Equality audit for the frozen family

The clipped-tangent family satisfies every hypothesis with `L0=L2=1`. On
`|x|<=a_kappa`,

```text
g_kappa(x)^2=tan(x)^2
 = exp(2[-log cos x])-1.
```

It therefore achieves equality in `(GG)` across the whole inner cell,
including the initial endpoint by continuity. This establishes a legal
extremal meaning for the family; it does not infer `(GG)` for the full class
from family equality.
