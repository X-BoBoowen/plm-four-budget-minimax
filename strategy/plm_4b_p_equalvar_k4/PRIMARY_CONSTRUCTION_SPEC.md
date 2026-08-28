# Frozen Primary Construction Specification

Status: `FROZEN BEFORE HARD-FAMILY RESULT`

## Only permitted route

Use `T in {-L,0,L}` with one support scale `L` and one variance `v0`, both depending only on the fixed regularity tuple. For a conditional mean `m`, use exactly

```text
p_+(m)=(v0+m^2+L m)/(2L^2),
p_-(m)=(v0+m^2-L m)/(2L^2),
p_0(m)=1-(v0+m^2)/L^2.
```

These formulas may be used only after proving nonnegativity, normalization, `E[T|X]=m`, `E[T^2|X]=v0+m^2`, `Var(T|X)=v0`, and all `T,u,pi` envelopes.

## Frozen interior parameterization

When `v_-<B0^2`, set `v0=v_-`,

```text
M_rho=min{1/64, v0/(4B0), (B0-sqrt(v0))/4},
L=sqrt(v0)+2M_rho,
eta=M_rho(b wedge s),
gamma=s/64.
```

The intended label-zero mean is `m=sigma eta phi_j`; label one has mean zero. Both labels use the same Walsh outcome signal `mu=sigma gamma phi_j`. The preregistered target coefficient is

```text
Delta=eta gamma/v0,
```

which is the value suggested by matching the conditional `TY` moment because `E[T^2|X]=v0` at mean zero. This is a hypothesis to be derived from the raw three-point masses, not an accepted common-channel identity.

The outcome route is the bounded binary channel `Y in {-1,1}` with conditional mean `beta T+mu(X)` whenever its probabilities are legal. No Gaussian, unbounded channel, label-specific support, alternate treatment support, or post-result amplitude change is permitted.

## Stop rule

The primary derivation stops immediately if the unique falsifier proves that the universal frozen target fails on a law-nonempty compatible tuple. A failed route may not be replaced inside K4.

