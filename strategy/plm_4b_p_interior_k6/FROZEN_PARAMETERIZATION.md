# Frozen K6 Parameterization

Freeze time: `2026-08-23T19:18:15.0821566+08:00`.

## K5 treatment channel

```text
v0=v_-,
M=min{1/64, v0/(4B0), (B0-sqrt(v0))/4},
L=sqrt(v0)+2M.
```

For `|m|<=M`, treatment support is exactly `{-L,0,L}` with

```text
p_+(m)=(v0+m^2+Lm)/(2L^2),
p_-(m)=(v0+m^2-Lm)/(2L^2),
p_0(m)=1-(v0+m^2)/L^2.
```

The values `v0,M,L` may not be changed.

## Nonparametric branch

```text
n>=16,  s^2>=q=n^-1/2,
w=b wedge s, N=2n, A=B0/2,
eta=(M/4)w,
gamma=s/256,
Delta=2 eta gamma/v0,
kappa=gamma+Delta eta,
p=ceil(exp(64 N s^2)).
```

The mathematical integer `p` is immutable; implementations may store only
`log p` or use symbolic bounds.

## Sole two-label family

For `z=sigma phi_j in {-1,+1}`:

```text
label 0: beta0=0,     pi0=z eta,  mu0=z gamma;
label 1: beta1=Delta, pi1=-z eta, mu1=z kappa.
```

Both labels use the same `v0`, support, coordinate set, and sign set. Given
`X,T=t`, `R=Y/A in {-1,+1}` has

```text
P(R=r|X,T=t)=1/2[1+r(beta_l t+mu_l(X))/A].
```

No constant, support atom, label, outcome alphabet, or scale may be retuned
after freeze.

