# Frozen-Mixture Divergence Certificate

For each label, mix uniformly over the same `2p` Walsh coordinate/sign
choices and use the exact common reference `Q`. G2 proves

```text
chi_l^2
=[H_N(K_l)-1]/p,
H_N(k)={(1+k)^N+(1-k)^N}/2.
```

Both kernels lie in `[0,1]`, so `(1-K_l)^N` is a real nonnegative term. For
`0<=k<=1`, `H_N(k)<=exp(Nk)`. Since

```text
p=ceil(exp(64Nt^2))>=exp(64Nt^2),
K_0<=t^2/9,
K_1<=t^2/256<=t^2/9,
```

each label satisfies

```text
chi_l^2
<=exp{-(64-1/9)Nt^2}.
```

In the nonparametric branch,

```text
Nt^2=2nt^2>=2sqrt(n)>=8,
```

so

```text
chi_l^2<exp(-511).
```

The ceiling only enlarges `p`; no approximation is made. By the standard
chi-square/TV inequality and the triangle inequality around the *same exact*
reference,

```text
TV(M_0^N,M_1^N)
<=TV(M_0^N,Q^N)+TV(M_1^N,Q^N)
<=1/2 sqrt(chi_0^2)+1/2 sqrt(chi_1^2)
<exp(-255.5)<1/2.
```

The off-coordinate entries are exactly one by Walsh orthogonality. No
numerical non-hit, materialized dictionary, or approximate reference enters
this bound.

