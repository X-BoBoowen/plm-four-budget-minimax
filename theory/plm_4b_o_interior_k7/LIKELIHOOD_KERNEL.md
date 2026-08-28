# G1 — Exact Likelihood-Coefficient Route

Put

```text
e=eta/A, d_u=Delta u/A.
```

Relative to
`Q(u,r)=1/2(a_u+r b_u e)=1/2a_u(1+r d_u)`, expand the raw masses.
For label zero,

```text
P_0,z=Q{1+z h_0},
h_0(u,r)=(b_u+r a_u e)/(a_u+r b_u e).
```

For label one,

```text
P_1,z=1/2(a_u+z b_u)(1+r d_u)
     =Q{1+z h_1},
h_1(u,r)=b_u/a_u.
```

The `r,Delta` outcome tilt is not omitted: the identical factor
`1+r d_u` cancels exactly and is nonzero by the strict tilt certificate.

## Centering

For label zero, summing `Qh_0=1/2(b_u+r a_u e)` over `r` leaves `b_u`; for
label one, summing `Qh_1=1/2b_u(1+r d_u)` also leaves `b_u`. Since
`sum_u b_u=0`, both kernels are exactly centered.

## Exact kernels

Direct summation yields

```text
K_0
=1/2 sum_{u,r}(b_u+r a_u e)^2/(a_u+r b_u e)
=sum_u a_u[b_u^2+a_u^2 e^2-2b_u^2 e^2]
              /(a_u^2-b_u^2 e^2),

K_1
=sum_{u,r}Q(u,r)(b_u/a_u)^2
=sum_u b_u^2/a_u
=gamma^2/(v0+gamma^2).
```

## Explicit bounds

Let `delta_u=b_u/a_u`. At side atoms
`|delta_u|<=t/4`, at zero it is zero, and
`e<=t/384`. Therefore `|delta_u e|<=1/1536` and

```text
|h_0|
<=t(1/4+1/384)/(1-1/1536)
=(388/1535)t<t/3.
```

Hence `0<=K_0<=t^2/9`. Also

```text
K_1<=M^2t^2/(16v0)<=t^2/256,
```

because `M<=v0/(4B0)` and `v0<B0^2`. Thus one may take the explicit
`C_0,rho=1/9`, `C_1,rho=1/256` (in fact universal under the frozen numerical
declaration), and both kernels lie in `[0,1]`.

