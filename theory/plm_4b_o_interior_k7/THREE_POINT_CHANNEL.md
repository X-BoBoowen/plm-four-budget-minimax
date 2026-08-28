# Frozen Three-Point Treatment Channel

Fix `rho` and put `v0=v_-`, `M=M_rho`, and `L=sqrt(v0)+2M` as frozen.
K5 proves

```text
M>0, L+M<B0, LM<=v0, v0+M^2<L^2.
```

For `|m|<=M`, define

```text
p_+(m)=(v0+m^2+Lm)/(2L^2),
p_-(m)=(v0+m^2-Lm)/(2L^2),
p_0(m)=1-(v0+m^2)/L^2.
```

Because `v0-LM>=0` and `v0+M^2<L^2`, these are nonnegative and sum to one.
At the frozen means `m=+-gamma`, `gamma=Mt/4<=M/4`, every probability is
strictly positive. Direct calculation gives

```text
E[T|X]=L(p_+-p_-)=m,
E[T^2|X]=L^2(p_++p_-)=v0+m^2,
Var(T|X)=v0.
```

Thus both labels, which use exactly the same `m=z gamma`, have the same
treatment residual `u=T-pi(X)` with

```text
E[u|X]=0, E[u^2|X]=v0 in [v_-,v_+].
```

The support is `{-L,0,L}`, `|T|<B0`, and
`|u|<=L+gamma<=L+M<B0`. This is the exact PLM residual-variance assertion;
the conditional variance of the binary outcome error is not asserted to be
`v0`.

