# Interior Equal-Variance P Hard Family

## Finite Walsh experiment

In the nonparametric branch let

```text
N=2n,
p=ceil(exp(64Ns^2)),
d=ceil(log_2(p+1)).
```

Take `X` uniform on the dyadic cube `{0,1}^d` and select any `p` distinct
nonconstant Walsh characters `phi_1,...,phi_p`. They are measurable,
mean-zero, Rademacher-valued, and pairwise orthogonal. Write
`z_{j,sigma}=sigma phi_j`.

## Frozen scales

With `w=b wedge s` and `A=B0/2`, set

```text
eta=Mw/4,
gamma=s/256,
Delta=2 eta gamma/v0,
kappa=gamma+Delta eta.
```

The two component labels associated with the same `z` are

```text
label 0: beta=0,     pi=z eta,  mu=z gamma;
label 1: beta=Delta, pi=-z eta, mu=z kappa.
```

Conditional on `X,T=t`, let `R=Y/A in {-1,+1}` have mean
`(beta t+mu(X))/A`.

## Frozen-scale legality

Because `w<=1`,

```text
eta<=M/4<=1/256,
gamma<=1/256.
```

Using `M<=v0/(4B0)` gives

```text
Delta<=1/(2048B0)<B0.
```

Also

```text
Delta eta/gamma=2eta^2/v0<=1/(2048B0)<=1/6144,
kappa<=2gamma<=1/128.
```

Finally `Leta/v0<=w/16`, so

```text
Delta L<=gamma/8,
|Delta t+z kappa|<=Delta L+kappa<17/2048<A.
```

Thus every outcome probability is strictly between zero and one. All
parameters and outcome means obey the frozen envelopes with constants that
depend only on `rho` through `M,L,v0`.

## Target gap

All components in label zero have target `0`; all components in label one
have target

```text
Delta=(M/(512v0))s(b wedge s).
```

It is strictly positive exactly when `s,b>0`.

