# Native Saturation Parametric Lower

Let `N=2n`, `A=B0/2`, and

```text
delta_n=1/(16 sqrt(n)).
```

Use a one-point covariate space, public singleton classes `G_mu=G_pi={0}`, `T=+-B0` with equal probabilities, and labels `theta in {-delta_n,+delta_n}`. Conditional on `T=t`, let `Y in {-A,+A}` with

```text
P_theta(Y=A|T=t)=1/2+theta t/B0.
```

## Law and envelope certificate

Since `|theta|<=1/16` and `t/B0 in {-1,+1}`, all probabilities lie in `[7/16,9/16]`. Their conditional mean is

```text
E_theta[Y|T=t]=A(2P(Y=A|T=t)-1)=theta t.
```

Thus `beta=theta`, `mu=pi=0`, `u=T`, and `epsilon=Y-theta T` satisfy the PLM and conditional mean-zero requirement. Moreover,

```text
|Y|=B0/2,
|theta T|<=B0/16,
|epsilon|<=9B0/16<B0,
|T|=|u|=B0.
```

The residual variance is exactly `B0^2`. Both labels share the same finite M1 pair, support, treatment law, and variance. Singleton complexities and approximation errors are zero, so this pair is admissible in every declared budget cell.

## Exact divergence bound

For either treatment sign, the two conditional Bernoulli parameters are `1/2+delta_n` and `1/2-delta_n` in some order. Therefore the one-observation KL is

```text
k(delta)=2delta log((1+2delta)/(1-2delta)).
```

For `0<=delta<=1/4`,

```text
log((1+2delta)/(1-2delta))
 <=4delta/(1-2delta)
 <=8delta,
```

so `k(delta)<=16delta^2`. Tensorization gives

```text
KL(P_+^N || P_-^N)
 <=16N delta_n^2
 =32n/(256n)=1/8.
```

Pinsker yields `TV(P_+^N,P_-^N)<=1/4`.

## Le Cam expected-L1 lower

For any estimator, threshold at zero. On a sign error its absolute loss is at least `delta_n`. Hence

```text
max_theta E_theta|hat beta-theta|
 >=(delta_n/2)(1-TV)
 >=3delta_n/8
 =3/(128 sqrt(n)).
```

Because the public singleton pair is contained in the outer pair supremum, this lower-bounds `R_{n,rho}^pair` for every declared budget cell and all `n>=1`.

## Matching saturation statement

K4's Borel estimator

```text
clip_{[-B0,B0]}[(N B0^2)^-1 sum_i T_iY_i]
```

has uniform risk at most `1/sqrt(2n)` over every nonempty public pair and law on S. Therefore, with the explicit nonempty-pair convention,

```text
3/(128 sqrt(n))
 <=R_{n,rho}^pair(a,s,b,t)
 <=1/sqrt(2n)
```

for all budgets and all `n>=1`. The lower is an outer-supremum lower using one admissible pair; a lower for every individual pair is neither required by Q1 nor claimed.

