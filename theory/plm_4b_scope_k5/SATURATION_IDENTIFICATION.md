# Saturation Identification Theorem

## Theorem

Fix `rho in S`. For every nonempty legal Q1/M1 law and almost every `X`,

```text
v=B0^2,
|u|=B0,
P(u=B0|X)=P(u=-B0|X)=1/2,
pi(X)=0,
T=u,
E[T^2|X]=B0^2.
```

Consequently,

```text
beta=E[TY]/B0^2.
```

## Conditional proof

Because `|u|<=B0`, the variable `Z=B0^2-u^2` is nonnegative. Since `v_-=B0^2`, legality gives `E[u^2|X]=v>=B0^2`, while boundedness gives the reverse inequality; hence `v=B0^2` and `E[Z|X]=0` almost surely. Conditional Markov reasoning gives `Z=0` almost surely under the regular conditional law, so `u` is supported on `{-B0,+B0}`. The equation `E[u|X]=0` makes the two conditional masses equal to one half.

Both support points occur with positive conditional probability. From `T=pi(X)+u` and `|T|<=B0`,

```text
pi(X)+B0<=B0,
pi(X)-B0>=-B0,
```

so `pi(X)=0` almost surely. This is a law-wide implication, not a hard-family property.

Finally,

```text
E[TY]
=beta E[T^2]+E[T mu(X)]+E[T epsilon]
=beta B0^2,
```

because `E[T|X]=0` and `E[epsilon|X,T]=0`.

## Consequence

Every nuisance-interaction lower term disappears on S. Deleting only P while retaining anchored, common-stochastic, or O interactions is incompatible with the same identification formula and the uniform moment estimator.

