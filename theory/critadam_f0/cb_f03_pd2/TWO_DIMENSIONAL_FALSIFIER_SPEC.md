# Frozen Two-Dimensional Falsifier Specification

## Status and no-switch rule

Grammar B was frozen in `PROBE_DESIGN_PROTOCOL.md` before route judgment.
It is the only PD2 hostile grammar. This document does not construct or run a
counterexample. Grammar A, a third grammar, parameter repair, or post-result
family switch is prohibited.

## Exact family

For `theta>=10`, define

```text
M_theta=sqrt(exp(2theta)-1),
a_theta=atan(M_theta),
```

and use the exact K0 primitive

```text
phi_theta(u)=-log(cos u),                       |u|<=a_theta,
             theta+M_theta(|u|-a_theta),        |u|>a_theta.
```

Freeze

```text
psi(y)=4log(cosh y),
mu=1/64,
f_theta(x,y)=phi_theta(x+psi(y))+(mu/2)y^2.
```

The problem parameters and initial point are

```text
d=2,
L0=L2=20,
epsilon=1,
y_1=1,
x_1=a_theta-4log(cosh 1),
Delta_theta=theta+1/128,
kappa_theta=20(theta+1/128).
```

Only `theta in {10,16,32,64}` may be used as future locator settings.

## Static class-accounting design

Writing

```text
u=x+psi(y), p=phi_theta'(u),
r=psi'(y)=4tanh y,
s=psi''(y)=4sech(y)^2,
```

gives the design identities

```text
grad f=(p,pr+mu y),
Hf=phi_theta''(u)[1;r][1,r]+diag(0,ps+mu)    a.e.
```

The frozen global certificate target uses
`|r|<=4`, `|s|<=4`, and
`|phi_theta''|<=1+p^2` a.e. Its prescribed arithmetic envelope is

```text
||Hf||_op
 <=17(1+p^2)+4|p|+1/64
 <=20+20p^2
 <=20+20||grad f||_2^2.
```

The composition is full-domain and `C1`; its gradient is locally absolutely
continuous across the two clipped-ridge join curves. Both terms are
nonnegative and vanish jointly at `(x,y)=(0,0)`, so `f_*=0`. At the frozen
initial point, `u=a_theta` and the exact gap is
`theta+1/128=Delta_theta`. These are design-level legality checks, not an
executed trajectory certificate.

## Intended rotation/EMA mechanism

The gradient direction of the dominant ridge component is proportional to
`(1,4tanh y)`. The two cross-sections `y=1` and `y=-1` have a static angular
separation exceeding `2 arctan(3)`, because `tanh(1)>3/4`. A valid hostile
execution would nevertheless have to certify that the **Adam trajectory**
experiences a large turn while its gradient norm remains above one, and that
the resulting shared debt

```text
R_t=eta_t[<g_t,D_t^{-1}(g_t-mhat_t)>]_+
```

persists long enough to prevent stationarity through the full horizon.
Static cross-section geometry alone has no negative evidentiary value.

## Ten-condition design audit

| Requirement | Disposition | Reason |
|---|---|---|
| 1. Full-domain, lower bounded, `C1` | PASS | Frozen primitive and quadratic term have these properties |
| 2. Gradient locally AC | PASS | Piecewise analytic composition with matching first derivatives |
| 3. Global Hessian-growth certificate | PASS at design-algebra level | The frozen `20+20||g||^2` envelope is explicit |
| 4. Fixed accounting | PASS | `L0=L2=20`, exact gap and `kappa_theta` are fixed |
| 5. Explicit initial point | PASS | `(a_theta-4log cosh 1,1)` |
| 6. No one-dimensional symmetry collapse | PASS | Both coordinates of the initial gradient are nonzero and the valley is curved |
| 7. Certifiable consecutive large rotation | FAIL | Static cross-sections are far apart, but bounded `psi''` and tiny normalized steps supply no frozen trajectory lemma forcing a large consecutive turn above accuracy |
| 8. EMA/coordinate failure mechanism | FAIL | The quantity is named, but no bounded certificate links it to persistent non-descent |
| 9. Trap/cycle or recovery beyond `T_F03` | FAIL | No finite invariant, return map, or monotone recovery observable is frozen; producing one would be an independent dynamics breakthrough |
| 10. One member kills the theorem | PASS conditionally | A full-horizon certified member would contradict the uniform quantifier |

## Required negative certificate

The only valid kill output is, for one frozen `theta`, exact or certified
evidence that

```text
||grad f_theta(x_t,y_t)||_2>1
for every 1<=t<=T_F03(theta).
```

Every class, gap, recurrence, bias-correction, shared-debt, rotation, and
full-horizon residual must be certified independently. One ascent, one
`(CB-d)` violation, a floating cycle, or a locator non-hit is rejected.

## Design disposition

`HOSTILE ROUTE FAILS REPRESENTATIVENESS BEFORE EXECUTION.` The grammar is a
legal nonseparable critical family and has static rotation geometry, but the
frozen design does not reduce full-horizon trapping to a bounded certificate.
No replacement is generated.

