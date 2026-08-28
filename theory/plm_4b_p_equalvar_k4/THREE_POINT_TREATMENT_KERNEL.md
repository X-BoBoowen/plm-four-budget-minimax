# Three-Point Treatment Kernel

For `T in {-L,0,L}` and conditional mean `m`, the frozen solution is

```text
p_+=(v0+m^2+Lm)/(2L^2),
p_-=(v0+m^2-Lm)/(2L^2),
p_0=1-(v0+m^2)/L^2.
```

Direct substitution gives `p_-+p_0+p_+=1`, `E[T|X]=m`, `E[T^2|X]=v0+m^2`, and hence `Var(T|X)=v0`. Nonnegativity is equivalent to

```text
v0+m^2 <= L^2,
v0+m^2 >= L|m|.
```

The preregistered sufficient conditions `v0+M^2<=L^2` and `LM<=v0` therefore cover every `|m|<=M`.

## Exact boundary obstruction

At the compatible singleton `v0=B0^2`, the treatment envelope gives `L<=B0`. For any nonzero mean range `M>0`, nonnegativity at `m=M` would require

```text
L^2 >= B0^2+M^2 > B0^2,
```

contradicting `L<=B0`. Thus the frozen three-point route cannot carry a nonzero propensity amplitude at this legal boundary. This alone would only kill the route; the model-wide argument in `PLM_AND_VARIANCE_CERTIFICATE.md` proves the stronger target refutation.

The exact rational diagnostic verifies an interior fixture and 768 boundary fixtures, but this analytic inequality is the controlling evidence.

