# Frozen O Hard Family

Let `X` be uniform on a finite dyadic group large enough to supply `p`
distinct nonconstant Walsh characters `phi_1,...,phi_p`. For
`j in [p]`, `sigma in {-1,+1}`, set

```text
z_j,sigma(x)=sigma phi_j(x) in {-1,+1}.
```

For both labels use

```text
pi_0(X)=pi_1(X)=z(X)gamma,
T|X ~ p_t(z gamma).
```

The labels are

```text
label 0: beta_0=0,     mu_0(X)=z(X)eta,
label 1: beta_1=Delta, mu_1(X)=0,
```

where

```text
gamma=(M/4)t,
eta=(a wedge t)/256,
Delta=gamma eta/(v0+gamma^2).
```

Let `A=B0/2`, `R=Y/A in {-1,+1}`, and

```text
P(R=r|X,T=u)=1/2[1+r{beta_l u+mu_l(X)}/A].
```

Then `epsilon=Y-beta_l T-mu_l(X)` satisfies
`E[epsilon|X,T]=0` exactly. Both labels use the same six observation atoms and
the same treatment residual variance `v0`. Their target separation is
`Delta`.

## Frozen scale legality

`gamma<=M`, `eta<=a`, and `Delta>0` whenever `a,t>0`. Also

```text
Delta L
 <= gamma eta L/v0
 <= eta/4
 <=1/1024<A,
```

because `gamma<=Mt/4` and `ML<=v0`. Hence every outcome probability is
strict. Moreover

```text
Delta
 <= (M/4)(1/256)/v0
 <=1/(4096B0)<B0.
```

All model envelopes follow from `B0>=3`, `M<=1/64`, `|Y|=A`, and the strict
support inequalities. Finally,

```text
Delta
= M t(a wedge t)/[1024(v0+gamma^2)]
>= c_Delta,rho t(a wedge t),

c_Delta,rho=M/[1024(v0+M^2/16)]>0,
```

since `t<=1` implies `gamma^2<=M^2/16`. The suggested constant is therefore
independently certified.

