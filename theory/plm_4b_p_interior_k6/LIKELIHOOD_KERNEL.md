# G1 — Likelihood-Coefficient Kernel

Put

```text
c=gamma/A,
k=kappa/A,
d_t=Delta t/A.
```

Relative to the exact common reference
`Q(t,r)=1/2(a_t+r b_t c)`, direct division of the raw masses gives

```text
P_0,z(t,r)=Q(t,r){1+z h_0(t,r)},
h_0(t,r)=(b_t+r a_t c)/(a_t+r b_t c),
```

and

```text
P_1,z(t,r)=Q(t,r){1+z h_1(t,r)},
h_1(t,r)=
 [r a_t k-b_t(1+r d_t)]/(a_t+r b_t c).
```

## Exact centering

Multiplying by `Q`, summing the label-zero coefficient over `r`, and then
over `t` gives `sum_t b_t=0`. For label one the corresponding `r` sum is
`-b_t`, again summing to zero. Therefore

```text
sum_{t,r}Q(t,r)h_l(t,r)=0, l=0,1.
```

## Exact algebraic expressions

Define `e_t=a_t k-b_t d_t`. The two exact one-observation kernels are

```text
K_0
=1/2 sum_{t,r}(b_t+r a_t c)^2/(a_t+r b_t c)
=sum_t a_t[b_t^2+a_t^2 c^2-2b_t^2 c^2]
       /(a_t^2-b_t^2 c^2),
```

and

```text
K_1
=1/2 sum_{t,r}{r a_t k-b_t(1+r d_t)}^2/(a_t+r b_t c)
=sum_t {a_t(b_t^2+e_t^2)+2b_t^2 c e_t}
       /(a_t^2-b_t^2 c^2).
```

These are finite rational/algebraic functions of the frozen parameters; no
big-O step has yet been used.

## Explicit uniform bounds

Write `delta_t=b_t/a_t`, with `delta_0=0`. At either side atom,

```text
|delta_t|=eta L/(v0+eta^2)<=s/16.
```

Further,

```text
c<=s/384,
k<=s/192,
|d_t|<=s^2/(1024B0)<=s/3072,
1-|delta_t|c>=1-1/6144.
```

Consequently

```text
|h_0|
 <=(s/16+s/384)/(1-1/6144)<s/15,
```

and

```text
|h_1|
 <={s/192+(s/16)(1+1/3072)}/(1-1/6144)<s/14.
```

Since `Q` is a probability law,

```text
0<=K_0<=s^2/225,
0<=K_1<=s^2/196.
```

Thus one may take the explicit constant `C_K,rho=1/196`—in fact universal
under the frozen numerical declaration. No `w^2`, `Nw^4`, zero denominator,
or near-saturation blow-up remains in the likelihood kernel.

