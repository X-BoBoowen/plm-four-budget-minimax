# Native Interior Parametric Lower

This lemma is proved directly in the frozen Q1/M1 experiment and is used only
to close the P term outside the nonparametric branch.

Fix `rho in I`, put `r0=sqrt(v0)` and

```text
d_rho=min{B0/16, B0/(16sqrt(v0))},
delta_n=d_rho/sqrt(n).
```

Take `X` constant, `G_mu=G_pi={0}`, and `T=u=+-r0` equiprobably. For labels
`theta=+-delta_n`, let `Y=A R`, `A=B0/2`, with

```text
P_theta(R=1|T=t)=1/2+theta t/B0.
```

Then `E[Y|T]=theta T`, so `beta=theta`, `mu=pi=0`, and
`epsilon=Y-theta T` has conditional mean zero. Both labels have exact
residual variance `v0`.

## Envelope certificate

Let `x_n=delta_n sqrt(v0)/B0`. By construction

```text
|x_n|<=1/(16sqrt(n))<=1/16,
|theta T|<=B0/16,
|epsilon|<=B0/2+B0/16=9B0/16.
```

All probabilities lie in `[7/16,9/16]`, and every frozen envelope holds.

## Native Le Cam calculation

For one observation the two conditional Bernoulli parameters are
`1/2+x_n` and `1/2-x_n`, in an order determined by the treatment sign. Thus

```text
KL_1=2x_n log((1+2x_n)/(1-2x_n))<=16x_n^2.
```

With `N=2n`, tensorization gives `KL_N<=1/8`, hence `TV<=1/4`. Thresholding
at zero yields

```text
R_n,rho^pair(a,s,b,t)
 >=3delta_n/8
 =c_q,rho q_n,
c_q,rho=3d_rho/8>0.
```

The singleton public pair is M1 and belongs to every declared budget cell.
No source lower theorem is invoked.

