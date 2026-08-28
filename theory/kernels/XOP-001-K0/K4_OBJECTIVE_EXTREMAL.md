# K4 — Objective extremal audit for `m > n`

Certificate status: `STRICT NONSHARP BOUNDS PROVED; EXACT EXTREMUM UNRESOLVED`

Credit status: `INSUFFICIENT FOR A PAPER-SCALE SIGNAL`

## Definitions

For a feasible `h=(h_1,...,h_m)`, let `P_k` be the projection onto the `k`th homogeneous Wiener chaos and define

`A_k(h)=sum_{i=1}^m ||P_k h_i||_2^2`.

Since the coordinates are centered and orthonormal,

`sum_{k>=1} A_k(h)=m`

and

`C_rho(h)=sum_{k>=1} rho^k A_k(h)`.

## Proposition K4.1 — Spectral upper bound

For `m>n`, every feasible measurable `h` satisfies

`C_rho(h) <= n rho+(m-n)rho^2`.

### Proof

1. Let `e_j(z)=z_j`, `j=1,...,n`, which is an orthonormal basis of the first chaos.
2. For each fixed `j`, Bessel's inequality applied to the orthonormal family `h_1,...,h_m` gives
   `sum_i |<h_i,e_j>|^2 <= ||e_j||_2^2=1`.
3. Summing over `j` gives
   `A_1(h)=sum_i||P_1h_i||_2^2<=n`.
4. For `k>=2`, `rho^k<=rho^2`. Hence
   `C_rho(h)<=rho A_1(h)+rho^2(m-A_1(h))`.
5. Because `rho-rho^2>0`, the right side is increasing in `A_1(h)`. Step 3 yields
   `C_rho(h)<=n rho+(m-n)rho^2`.

Equivalently,

`L_rho(h)>=2m-2[n rho+(m-n)rho^2]`.

## Proposition K4.2 — The spectral bound is never attained

For `m>n`, no feasible `h` attains `n rho+(m-n)rho^2`.

### Proof

1. Equality in Proposition K4.1 would require `A_1(h)=n` and `A_k(h)=0` for every `k>=3`.
2. The identity `A_1(h)=n` means equality holds in every Bessel inequality used above.
3. Equality in Bessel's inequality implies every first-chaos basis element `e_j` belongs to the closed span of `h_1,...,h_m`.
4. Hence there is an `n x m` matrix `B` such that `Z=B h(Z)` almost surely.
5. Put `Y=h(Z)`. Then `Y~N(0,I_m)`, while `BY=Z~N(0,I_n)`. The equality of covariance gives `BB^T=I_n`.
6. Extend the rows of `B` to an orthogonal `m x m` matrix. After this orthogonal change of coordinates, write `Y=(Z,W)` where `W~N(0,I_{m-n})` and `W` is independent of `Z`.
7. Yet `Y=h(Z)` makes `W` a measurable function of `Z`.
8. A random variable measurable with respect to `sigma(Z)` and independent of `sigma(Z)` is almost surely constant: for every Borel set `A`, its event `{W in A}` is independent of itself and therefore has probability zero or one.
9. This contradicts the nondegenerate `N(0,I_{m-n})` law of `W`.

The contradiction already follows from `A_1(h)=n`; the second-chaos equality condition is not needed.

## Proposition K4.3 — A uniform but nonconstructive deficit

For every fixed positive `n<m` and `0<rho<1`, there exists a number

`delta_{n,m,rho}>0`

such that every feasible `h` satisfies

`C_rho(h) <= n rho+(m-n)rho^2-delta_{n,m,rho}`.

This proposition gives neither a formula nor a certified numerical value for `delta_{n,m,rho}`.

### Proof by contradiction

1. Suppose there is a sequence of feasible maps `h^(r)` whose correlations converge to
   `U=n rho+(m-n)rho^2`.
2. The exact gap identity is
   `U-C_rho(h)=(rho-rho^2)(n-A_1(h))+sum_{k>=3}(rho^2-rho^k)A_k(h)`.
3. Every term on the right is nonnegative. Convergence of the left side to zero implies
   `A_1(h^(r))->n`
   and
   `sum_{k>=3}A_k(h^(r))->0`.
   For the second assertion, use `rho^2-rho^k>=rho^2-rho^3>0` for `k>=3`.
4. Let `V` be the sum of the first and second chaoses. For finite `n`, `V` is finite dimensional.
5. Step 3 says that the squared `L2` distance from every coordinate of `h^(r)` to `V`, summed over coordinates, tends to zero.
6. The projections onto `V` are bounded. Passing to a subsequence in this finite-dimensional space gives vector-valued strong `L2` convergence
   `h^(r)->g`,
   where every coordinate of `g` lies in `V`.
7. Strong `L2` convergence implies convergence in probability. Since every `h^(r)(Z)` has the same `N(0,I_m)` law, `g(Z)` also has law `N(0,I_m)`.
8. We now show that a degree-at-most-two polynomial of `Z` with a Gaussian law must be affine. Write a centered such polynomial as
   `q(Z)=a^TZ+Z^TBZ-tr(B)`,
   with `B` symmetric.
9. If `B` has a nonzero eigenvalue `lambda`, the Gaussian quadratic-form integral for `E exp(tq(Z))` ceases to be finite at a finite real `t` on the sign side where `1-2t lambda` reaches zero. The linear term cannot restore integrability along that eigenvector.
10. A Gaussian random variable has a finite moment-generating function for every real `t`. Therefore `B=0`.
11. Applying steps 8–10 to every coordinate of `g` makes all `g_i` first-chaos linear forms.
12. The law `g(Z)~N(0,I_m)` would then require `m` orthonormal vectors in the `n`-dimensional first chaos, which is impossible when `m>n`.
13. The contradiction rules out a sequence approaching `U`. Thus the supremum lies a positive distance below `U`.

## Proposition K4.4 — The first-chaos ceiling can be approached

There are feasible maps `h^(K)` such that

`C_rho(h^(K))->n rho`.

Consequently

`n rho <= sup_{h in H_nm} C_rho(h) < n rho+(m-n)rho^2`.

### Construction and proof

1. Write the independent uniforms `Phi(Z_1),...,Phi(Z_n)` as `n` independent binary streams.
2. For each `K`, permute all input bits into `m` output streams so that, for each `r<=n`, the first `K` bits of output stream `r` equal the first `K` bits of input stream `r`. Allocate every remaining input bit bijectively among all still-empty output positions, with outputs `n+1,...,m` using only input positions beyond `K`.
3. A permutation of the independent Bernoulli bits leaves all output bits independent Bernoulli. After applying `Phi^{-1}`, the resulting map `h^(K)` is feasible and has exact `N(0,I_m)` output law.
4. For `r<=n`, the first `K` binary digits of the output uniform and `Phi(Z_r)` agree. Hence the output coordinate converges almost surely to `Z_r`.
5. Both variables in step 4 have the fixed `N(0,1)` marginal law. Their squares form a uniformly integrable family, so the convergence also holds in `L2`.
6. Since `T_rho` is an `L2` contraction,
   `<h_r^(K),T_rho h_r^(K)>-><Z_r,T_rho Z_r>=rho`
   for `r<=n`.
7. For `r>n`, the coordinate `h_r^(K)` uses only bits beyond position `K`. It is centered and is independent of the sigma-field generated by all first `K` input bits.
8. Conditional expectations onto those increasing finite-bit sigma-fields converge in `L2`. Step 7 therefore makes `h_r^(K)` converge weakly to zero in centered `L2(gamma_n)`.
9. On centered `L2(gamma_n)`, `T_rho` is compact: its chaos eigenvalues are `rho^k`, each eigenspace has finite dimension, and the eigenvalues tend to zero.
10. Compactness converts the weak convergence in step 8 into `||T_rho h_r^(K)||_2->0`. Hence
    `<h_r^(K),T_rho h_r^(K)>->0`
    for `r>n`.
11. Summing steps 6 and 10 gives the claimed limit `n rho`.

## What K4 does not establish

- It does not determine the exact supremum for `m>n`.
- It does not prove that the supremum equals `n rho`.
- It does not exhibit the size or scaling of `delta_{n,m,rho}`.
- It does not turn the measurable digit maps into stable or neural representations.
- It does not support a claimed phase transition beyond the regularity divide already exposed by K2 and K3.

## Independent cross-check and counterexample pressure

The upper bound can also be read as a Ky Fan trace bound for the compression of `T_rho` to the `m`-dimensional subspace spanned by the output coordinates, with the additional requirement that the entire output vector be jointly Gaussian. The unconstrained `m`-subspace spectral sum is exactly `n rho+(m-n)rho^2`; Proposition K4.2 shows that the joint-Gaussian factor constraint prevents equality.

The strongest pressure against a positive signal is the construction in Proposition K4.4: exact Gaussian feasibility can move almost all useful low-chaos correlation into `n` coordinates while hiding the additional independent coordinates in arbitrarily fine input bits. The objective can therefore reward an infinite-precision pathology that has no locally Lipschitz implementation.

