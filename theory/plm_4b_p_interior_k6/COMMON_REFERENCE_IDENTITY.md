# Exact Common-Reference Identity

Let `c=gamma/A`. Averaging label zero over `z=+1,-1` gives

```text
Q_0(t,r)=1/2(a_t+r b_t c).
```

For label one, sign averaging gives

```text
Q_1(t,r)
=1/2[a_t+r{a_t Delta t-b_t kappa}/A].
```

Hence equality is equivalent to

```text
Delta a_t t=b_t(kappa+gamma).
```

## Side atoms

For `t=+-L`, substitute

```text
a_t=(v0+eta^2)/(2L^2),
b_t=eta t/(2L^2).
```

After multiplying by `2L^2/t`, the desired equality is

```text
Delta(v0+eta^2)=eta(kappa+gamma).
```

But

```text
Delta(v0+eta^2)
=2eta gamma+Delta eta^2
=eta(gamma+Delta eta+gamma)
=eta(kappa+gamma).
```

## Zero atom

At `t=0`, both sides are zero because `b_0=0`. Therefore the equality holds
at every atom and both labels have exactly the common reference

```text
Q(t,r)=1/2(a_t+r b_t gamma/A).
```

## Strict positivity

For side atoms,

```text
|b_t|/a_t=eta L/(v0+eta^2)<=s/16,
```

while `gamma/A<=s/384`. Thus `a_t>|b_t|gamma/A`. At zero,
`Q(0,r)=a_0/2>0`. Every reference atom is strictly positive.

This is exact equality, not an approximation or diagnostic observation.

