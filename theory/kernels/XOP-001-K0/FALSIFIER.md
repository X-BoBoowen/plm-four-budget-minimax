# XOP-001-K0 Authorized Falsifier

Falsifier budget: `ONE USED / ONE AUTHORIZED`

Family: `n=1, m=2` binary digit splitting only.

## Construction

For `Z~N(0,1)`, let `U=Phi(Z)=0.b_1b_2...`. For every positive integer `K`, create two output bit streams by a bijective permutation of the input bits with these properties:

1. the first output begins with `b_1,...,b_K`;
2. all its remaining slots and every slot of the second output receive the unused bits;
3. the second output uses only bits with indices greater than `K`.

Let the two output uniforms be `U_1^(K),U_2^(K)` and put

`h^(K)(Z)=(Phi^{-1}(U_1^(K)),Phi^{-1}(U_2^(K)))`.

## Independent certificates

### Exact feasibility

The transformation is a permutation of an i.i.d. Bernoulli bit sequence into two disjoint infinite subsequences. The two output streams are independent Bernoulli sequences. Thus the output uniforms are independent and uniform, and

`h^(K)#gamma_1=gamma_2`

exactly for every `K`.

### First-coordinate limit

The first `K` bits of `U_1^(K)` and `U` agree, so `U_1^(K)->U` almost surely. Gaussianization and uniform integrability give

`Phi^{-1}(U_1^(K))->Z` in `L2`.

Therefore its Ornstein–Uhlenbeck correlation converges to `rho`.

### Second-coordinate limit

The second coordinate uses only input bits beyond `K`, is centered with unit norm, and converges weakly to zero in centered `L2(gamma_1)`. Compactness of `T_rho` gives

`<h_2^(K),T_rho h_2^(K)>->0`.

### Objective result

Hence

`C_rho(h^(K))->rho`

and

`L_rho(h^(K))->4-2rho`.

For each finite `K`, the second coordinate is nonconstant. Its chaos expansion has positive squared mass, and all eigenvalues `rho^k` are positive, so its individual correlation is strictly positive. This fact does not determine whether the total correlation is above or below `rho` at finite `K`.

## What this falsifies

- It falsifies the intuition that exact two-dimensional Gaussian output from one Gaussian input is measure-theoretically impossible.
- It falsifies any proof that treats output independence as requiring two geometrically separate input directions.
- It shows why finite-dimensional geometric reasoning cannot be applied without a regularity assumption.
- It shows that the exact measurable objective admits increasingly fine encodings whose extra coordinate has vanishing noise stability.

## What this does not falsify

- It does not refute the strict spectral upper bound in K4.
- It does not determine the exact measurable optimum.
- It does not produce a locally Lipschitz or finite-network realization.
- It does not establish a useful representation-learning mechanism.

## Evidence labels

- Exact symbolic: feasibility, independence, marginal laws, and the bit-prefix construction.
- Certified analytical limit: `C_rho(h^(K))->rho`.
- Floating-point estimate: none.
- Heuristic search result: none.

No search non-hit or numerical solver status is used as a mathematical certificate.

