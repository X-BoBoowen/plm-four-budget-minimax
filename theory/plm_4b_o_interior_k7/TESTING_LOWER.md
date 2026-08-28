# Testing Lower and Explicit Constant

Assume first `n>=16`, `t^2>=q_n=n^-1/2`, and
`t(a wedge t)>0`. Mix uniformly over the same latent coordinate/sign set
within each label. Every law in label zero has target `0`; every law in label
one has target `Delta`. The public pair is common and the mixture certificate
gives

```text
TV(M_0^N,M_1^N)<=1/2.
```

Threshold any estimator at `Delta/2`. On a testing error its absolute target
loss is at least `Delta/2`, so the equally weighted Bayes risk is

```text
1/2 E_M0|hat beta|+1/2 E_M1|hat beta-Delta|
>=Delta/4 {1-TV(M_0^N,M_1^N)}
>=Delta/8.
```

For every estimator, the law supremum within this one public pair dominates
the Bayes average. Taking the estimator infimum and then using this pair in
the outer Q1 supremum yields

```text
R_n,rho^pair(a,s,b,t)
>=Delta/8
>=c_np,rho t(a wedge t),

c_np,rho=M/[8192(v0+M^2/16)]>0.
```

If the target product is zero, the same inequality is the trivial
nonnegativity of risk and needs no separated mixture.

## Native-q closure

K6's independently certified native strict-interior family, hash
`85BB87B7AF833F2C0E19F420EF9ABD87B8A892AEE9B0D4F840F418DB640C25D0`,
uses the same fixed tuple, Q1 minimax order, `N=2n`, and a singleton M1 pair
eligible for every budget. It proves

```text
R_n,rho^pair(a,s,b,t)>=c_q,rho q_n,
c_q,rho=3d_rho/8,
d_rho=min{B0/16,B0/(16sqrt(v0))}>0.
```

The two lower certificates concern the same minimax number. They are used by
maximum/branch comparison only; their Bayes risks are never added.

If `t^2<q_n`, then `t(a wedge t)<=t^2<q_n`. If `n<16`, then
`t(a wedge t)<=1<=4q_n`. Consequently, for all `n` and budgets,

```text
R_n,rho^pair(a,s,b,t)
>=c_O,rho t(a wedge t),

c_O,rho=min{
  M/[8192(v0+M^2/16)],
  3d_rho/32
}>0.
```

No outer-pair `sup` and estimator `inf` are exchanged.

