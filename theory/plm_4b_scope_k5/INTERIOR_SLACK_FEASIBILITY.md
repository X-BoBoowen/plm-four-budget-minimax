# Strict-Interior Slack Feasibility Theorem

## Explicit construction

Fix `rho in I` and put

```text
v0=v_-,
g_rho=B0-sqrt(v0)>0,
M_rho=min{1/64, v0/(4B0), g_rho/4},
L_rho=sqrt(v0)+2M_rho.
```

All quantities depend only on `rho`; in particular they do not depend on a label, coordinate, sign, budgets, or `n`. Since every entry in the minimum is positive, `M_rho>0`.

## Three controlling inequalities

First,

```text
L_rho+M_rho
=sqrt(v0)+3M_rho
<=sqrt(v0)+3g_rho/4
<B0.
```

Hence `L_rho<B0`. Second, since `L_rho<=B0`,

```text
L_rho M_rho<=B0 M_rho<=v0/4<=v0.
```

Third,

```text
L_rho^2-(v0+M_rho^2)
=4sqrt(v0)M_rho+3M_rho^2>0.
```

Thus

```text
v0+M_rho^2<=L_rho^2,
L_rho M_rho<=v0,
L_rho+M_rho<=B0.
```

## Probability and moment certificate

For every `|m|<=M_rho`, define

```text
p_+(m)=(v0+m^2+L_rho m)/(2L_rho^2),
p_-(m)=(v0+m^2-L_rho m)/(2L_rho^2),
p_0(m)=1-(v0+m^2)/L_rho^2.
```

The first and third controlling inequalities give `p_0>=0`. For either sign,

```text
v0+m^2-L_rho|m|
>=v0-L_rho M_rho>=0,
```

so `p_+,p_->=0`. Direct algebra gives

```text
p_-+p_0+p_+=1,
E[T|X]=L_rho(p_+-p_-)=m,
E[T^2|X]=L_rho^2(p_++p_-)=v0+m^2,
Var(T|X)=v0.
```

The support satisfies `|T|<=L_rho<B0`, and `u=T-m` satisfies

```text
|u|<=L_rho+|m|<=L_rho+M_rho<B0.
```

## Exact equivalence and degeneration

Strict interior is sufficient. It is also necessary for a nonzero mean interval: at `v0=B0^2`, variance saturation forces `pi=m=0`. As `v_-=v0` approaches `B0^2`,

```text
M_rho<=[B0-sqrt(v_-)]/4 ->0.
```

This theorem certifies only support/moment feasibility. It does not certify an outcome channel, observational closeness, mixture Gram matrix, testing lower, or any four-budget component.

