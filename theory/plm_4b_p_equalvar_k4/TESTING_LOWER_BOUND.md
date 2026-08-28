# Testing Verdict and Uniform Boundary Upper

Let `N=2n` and define, for every fixed public `Gamma`,

```text
tilde_beta=(1/(N B0^2)) sum_{i=1}^N T_i Y_i,
hat_beta=projection of tilde_beta to [-B0,B0].
```

This is a Borel sample function using only the frozen regularity tuple. By the exact boundary identity, it is unbiased before clipping. Since `|T_iY_i|<=B0^2`,

```text
E|tilde_beta-beta|
 <= sqrt(Var(tilde_beta))
 <= 1/sqrt(N)=1/sqrt(2n).
```

Projection cannot increase loss because `beta in [-B0,B0]`. Therefore, for every public M1 pair,

```text
inf_delta sup_{P in P(Gamma)} E|delta-beta(P)| <= 1/sqrt(2n),
```

and taking the outer pair supremum preserves the same upper bound:

```text
R_n^pair(a,s,b,t)<=1/sqrt(2n)
```

at `rho_*`, for every budget cell.

For `(a,s,b,t)=(0,1,1,0)`, the frozen target would require `R_n^pair>=c_P(rho_*)>0` for all `n`, contradicting the display for any integer `n>1/(2c_P(rho_*)^2)`. Thus the requested lower-testing chain cannot exist; a stronger exact upper refutes it.

