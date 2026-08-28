# Fuzzy-Mixture Divergence Certificate

For each label `l`, let `M_l^N` be the uniform mixture over all `2p` choices
`(j,sigma)`. Every component in a given label has the same target, and both
mixtures are compared with the common `Q^N`.

The direct Gram certificate gives exactly

```text
chi_l
=[{(1+K_l)^N+(1-K_l)^N}/2-1]/p.
```

Because `0<=K_l<=s^2/196<=1/196`, both powers have the stated real,
nonnegative domain. Using `(1+K)^N<=exp(NK)` and `(1-K)^N<=1`,

```text
chi_l<=exp(NK_l)/p
     <=exp[-(64-1/196)Ns^2].
```

In the frozen branch `n>=16` and `s^2>=n^-1/2`, hence

```text
Ns^2=2ns^2>=2sqrt(n)>=8,
chi_l<exp(-511)<1/16.
```

Therefore

```text
TV(M_l^N,Q^N)<=1/2 sqrt(chi_l)<1/8,
TV(M_0^N,M_1^N)<1/4<=1/2.
```

## Dictionary and boundary audit

- `p=ceil(exp(64Ns^2))` is finite and satisfies the required lower bound.
- Since `ceil x<=2x` for `x>=1`, the same `p` satisfies the M1 complexity
  upper used in the budget certificate.
- The dictionary is never materialized numerically; log-domain evaluation
  prevents overflow without changing `p`.
- Distinct-coordinate Gram entries equal one exactly by Walsh orthogonality.
- At `s=0`, `p=1`, `K_l=Delta=0`, and the P target is zero; this lies outside
  the nonparametric mixture branch.
- Small `Ns^2` is handled by the native parametric branch, not by pretending
  the exponential inequality is stronger than it is.

The TV result is analytic. High-precision non-hits are recorded separately
and receive no proof credit.

