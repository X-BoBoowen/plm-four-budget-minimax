# K3 — Measurable feasibility for every output dimension

Certificate status: `PROVED BY EXPLICIT CONSTRUCTION`

Credit status: `MEASURE-ISOMORPHISM FACT — ZERO PAPER CREDIT`

## Proposition K3

For every positive `n,m`, the measurable feasibility class

`H_nm={h:R^n->R^m Borel measurable : h#gamma_n=gamma_m}`

is nonempty. When `m>n`, the construction can be exact only by leaving the locally Lipschitz class covered by K2.

## The `n=1,m=2` digit construction

1. Let `Z~N(0,1)` and set `U=Phi(Z)`. Then `U` is uniform on `(0,1)`.
2. Away from the dyadic rationals, write the unique non-terminating binary expansion
   `U=0.b_1 b_2 b_3 ...`.
   Fix either expansion on the dyadic null set so the resulting maps are Borel.
3. Define
   `U_1=0.b_1 b_3 b_5 ...` and `U_2=0.b_2 b_4 b_6 ...`.
4. Under Lebesgue measure, the binary digits of `U` are independent Bernoulli `(1/2)` variables, modulo the null set already fixed.
5. The two subsequences in step 3 use disjoint digit sets. Hence `U_1` and `U_2` are independent uniform random variables.
6. Define
   `h(Z)=(Phi^{-1}(U_1),Phi^{-1}(U_2))`.
7. Step 5 implies `h(Z)~N(0,I_2)`, so `h#gamma_1=gamma_2`.

Every statement above is a law identity; no grid or floating-point approximation is involved.

## General construction

For finite `m`, partition the positive integers into `m` disjoint infinite sets `S_1,...,S_m`. From the binary expansion of `Phi(Z_1)`, form `U_j` by reading the digits indexed by `S_j` in increasing order. The disjoint subsequences are independent uniforms, and

`h(z)=(Phi^{-1}(U_1),...,Phi^{-1}(U_m))`

pushes `gamma_n` to `gamma_m`. Only the first input coordinate is needed. This proves nonemptiness for every `n,m` without invoking a hidden random seed.

## Regularity audit

For the odd/even construction, choose a non-dyadic point and change an input digit at location about `2k` without changing earlier digits. The input displacement can be of order `2^{-2k}`, while the first output-uniform coordinate changes at order `2^{-k}`. The ratio diverges with `k`. On compact subintervals away from `0` and `1`, `Phi` and `Phi^{-1}` have finite, nonzero derivatives, so this divergent ratio survives Gaussianization at corresponding finite points. The map is not locally Lipschitz. The fixed dyadic convention also creates boundary discontinuities.

This is consistent with K2. A finite network with locally Lipschitz components cannot represent this exact map.

## Collapse and redundancy audit

Because the output law is exactly `N(0,I_m)`:

- no output coordinate is almost surely constant;
- the covariance has full rank;
- no nonzero vector `a` satisfies `a^T h(Z)=0` almost surely;
- the coordinates are mutually independent.

Thus literal coordinate collapse and linear redundancy are incompatible with the exact constraint. The fact that all output coordinates are deterministic functions of a single nonatomic input does not contradict their independence: disjoint infinite digit subsequences carry independent sigma-fields. Calling this measure-theoretic encoding “non-redundant representation learning” would ignore its extreme instability and lack of finite-network realizability.

## Boundary audit

- `m<=n`: K1 provides regular linear feasible maps, so digit splitting is unnecessary.
- `m>n`: measurable feasibility and locally Lipschitz infeasibility coexist.
- The construction uses infinite precision. No claim is made for finite-bit inputs or approximate pushforwards.
- Null-set conventions do not alter the pushforward law but can alter pointwise continuity claims; none are used as a certificate here.

## Independent cross-check

Both `(R,gamma_1)` and `(R^m,gamma_m)` are nonatomic standard Borel probability spaces. The measure-isomorphism theorem yields a measure-preserving Borel isomorphism modulo null sets. The digit construction is a concrete instance of that abstract fact.

## Attempted counterexample

The dimension-counting objection “one scalar cannot contain two independent Gaussians” assumes geometric regularity or finite information. It is false for measurable infinite-precision maps, as steps 1–7 provide an exact witness.
