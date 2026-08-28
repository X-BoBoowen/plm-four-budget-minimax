# PLM, Variance, and Observable-Moment Certificate

## PLM laws

For each label,

```text
T=pi(X)+u, pi(X)=z gamma,
E[u|X]=0, E[u^2|X]=v0,
Y=beta_l T+mu_l(X)+epsilon,
E[epsilon|X,T]=0.
```

The exact treatment moments are

```text
E[T|X]=z gamma,
E[T^2|X]=v0+gamma^2,
Var(T|X)=v0.
```

Thus the arbitrary interval is met even when it is the singleton `{v0}`.
The label-independent `gamma^2` term changes neither variance nor reference
identity.

## Observable matching

For label zero,

```text
E_0[TY|X]
=E[T z eta|X]
=gamma eta.
```

For label one,

```text
E_1[TY|X]
=Delta E[T^2|X]
=Delta(v0+gamma^2)
=gamma eta.
```

The conditional outcome means generally differ:
`E_0[Y|X]=z eta`, whereas `E_1[Y|X]=z Delta gamma`. No equality of these
means is claimed or used.

## Envelopes

`|pi|<=M/4`, `|mu|<=1/256`, `|beta|<1`, `|T|<B0`, `|u|<B0`, and
`|Y|=B0/2`. For label zero,
`|epsilon|<=B0/2+1/256<B0`; for label one,
`|epsilon|<=B0/2+1/1024<B0`. All outcome tilts are strict. No assumption
beyond the frozen strict-interior tuple and standing Q1/M1 declaration is
introduced.

