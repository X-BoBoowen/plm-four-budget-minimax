# PLM, Variance, and Envelope Certificate

## Exact treatment variance

Label zero has conditional treatment mean `z eta`; label one has mean
`-z eta`. The frozen three-point identities give, for both labels,

```text
E[T^2|X]=v0+eta^2,
Var(T|X)=v0.
```

Thus all components share the same variance `v0=v_- in [v_-,v_+]`, including
singleton variance intervals.

## Outcome equation

The binary channel has

```text
E[Y|X,T]=beta_l T+mu_l(X).
```

With `epsilon=Y-beta_l T-mu_l(X)`, this proves
`E[epsilon|X,T]=0` exactly.

## Matching outcome marginal

For label zero,

```text
E_0[Y|X]=0*(z eta)+z gamma=z gamma.
```

For label one,

```text
E_1[Y|X]
=Delta(-z eta)+z kappa
=z(-Delta eta+gamma+Delta eta)
=z gamma.
```

## Matching observable `TY` moment

Using `E[TY|X]=beta E[T^2|X]+mu E[T|X]`, label zero gives

```text
E_0[TY|X]=eta gamma.
```

Label one gives

```text
E_1[TY|X]
=Delta(v0+eta^2)-eta kappa
=Delta v0-eta gamma
=eta gamma,
```

where `Delta v0=2eta gamma` and `kappa=gamma+Delta eta` were used explicitly.

## Frozen envelopes

The channel certificate gives `|T|<B0` and `|u|<B0`. The scale audit gives
`|beta|,|pi|,|mu|<B0` and

```text
|beta T+mu|<=Delta L+kappa<A=B0/2.
```

Since `|Y|=A`,

```text
|epsilon|<=A+|beta T+mu|<B0.
```

Every frozen PLM and envelope condition therefore holds uniformly over
labels, coordinates, signs, and mixture components.

