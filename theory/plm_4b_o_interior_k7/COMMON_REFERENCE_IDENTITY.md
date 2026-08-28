# Exact Common-Reference Identity

Averaging the label-zero raw laws over `z=+-1` gives

```text
Q_0(u,r)=1/2(a_u+r b_u eta/A).
```

Averaging label one gives

```text
Q_1(u,r)=1/2 a_u(1+r Delta u/A).
```

These agree atomwise exactly iff

```text
Delta a_u u=b_u eta.
```

For `u=+-L`, substitute the displayed side-atom coefficients. After
multiplication by `2L^2/u`, the identity is precisely

```text
Delta(v0+gamma^2)=gamma eta,
```

which is the frozen definition of `Delta`. At `u=0`, both sides are zero
because `b_0=0`; this atom is checked separately rather than cancelled.

Therefore the exact common reference is

```text
Q(u,r)=1/2(a_u+r b_u eta/A)
      =1/2 a_u(1+r Delta u/A).
```

It has no zero atom. Indeed at a side atom

```text
|b_u|/a_u=gamma L/(v0+gamma^2)<=t/4,
eta/A=(a wedge t)/(128B0)<=t/384,
```

so `|b_u eta/A|/a_u<=1/1536`; at zero, `Q(0,r)=a_0/2>0`.
This is exact equality, not approximate moment matching.

