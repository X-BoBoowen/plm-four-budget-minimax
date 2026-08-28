# K1 — The regime `m <= n`

Certificate status: `PROVED IN THE FROZEN SOURCE MODEL`

Credit status: `CORRECT BUT ROUTINE — ZERO PAPER CREDIT`

## Proposition K1

Let `m<=n`, `0<rho<1`, and let `h:R^n->R^m` be Borel measurable with `h#gamma_n=gamma_m`. Then

`C_rho(h) <= m rho`

and therefore

`L_rho(h) >= 2m(1-rho)`.

Equality holds if and only if, modulo a `gamma_n`-null set,

`h(z)=Qz`,

where `Q` is an `m x n` matrix satisfying `QQ^T=I_m`. Consequently every orthonormal-row projection is an optimizer and there is no preferred latent subspace under the isotropic source model.

## Proof certificate

1. Write `h=(h_1,...,h_m)`. The pushforward identity says that the random vector `(h_1(Z),...,h_m(Z))` has law `N(0,I_m)`.
2. Hence, for every `i,j`,
   `E h_i(Z)=0` and `E[h_i(Z)h_j(Z)]=delta_ij`.
3. Thus the functions `h_1,...,h_m` form an orthonormal family in the centered subspace of `L2(gamma_n)`.
4. Decompose each coordinate into homogeneous Wiener chaoses:
   `h_i=sum_{k>=1} h_{i,k}`, with mutually orthogonal `h_{i,k}`.
   The sum starts at `k=1` because `h_i` is centered.
5. The Ornstein–Uhlenbeck operator acts by
   `T_rho h_{i,k}=rho^k h_{i,k}`.
6. Therefore
   `<h_i,T_rho h_i>=sum_{k>=1} rho^k ||h_{i,k}||_2^2`.
7. Since `0<rho<1`, `rho^k<=rho` for every `k>=1`.
8. Since `||h_i||_2^2=sum_{k>=1}||h_{i,k}||_2^2=1`, step 6 gives
   `<h_i,T_rho h_i><=rho`.
9. Summing step 8 over the `m` coordinates gives `C_rho(h)<=m rho`.
10. Stationarity gives `h(Z)` and `h(Z')` the same `N(0,I_m)` law, so each has squared norm expectation `m`.
11. Expanding the squared difference gives
    `L_rho(h)=2m-2 E<h(Z),h(Z')>=2m-2C_rho(h)`.
12. Combining steps 9 and 11 yields `L_rho(h)>=2m(1-rho)`.

## Equality audit

Equality in step 8 holds exactly when `h_{i,k}=0` for every `k>=2`. Thus equality in the summed inequality forces every coordinate into the first Wiener chaos. The first chaos of `gamma_n` consists of linear forms, so there are row vectors `q_i in R^n` such that `h_i(z)=q_i^T z` almost surely. The covariance identities in step 2 become `q_i^Tq_j=delta_ij`, or `QQ^T=I_m`.

Conversely, if `QQ^T=I_m`, then `QZ~N(0,I_m)`, so `h(z)=Qz` is feasible. Moreover `QZ'=rho QZ+sqrt(1-rho^2)Qeta`, whence `C_rho(h)=m rho` and `L_rho(h)=2m(1-rho)`.

Such a matrix exists precisely when `m<=n`. This completes both attainability and the equality characterization.

## Boundary and interpretation audit

- `m=n`: the optimizers are orthogonal transformations. The objective does not identify a coordinate system.
- `m<n`: the optimizers are all orthonormal-row projections. The objective does not identify which `m`-dimensional row subspace to use.
- `m=1`: equality means a unit linear functional; a nonlinear Gaussian-valued coordinate has strictly larger loss.
- The conclusion is distributional and almost sure. It does not assert an everywhere-linear version of an arbitrary measurable optimizer.
- Any claimed nonlinear “superposition advantage” in this isotropic exact-Gaussian regime is absent: mixing input coordinates is already represented by the rows of `Q`.

## Independent cross-check

For every centered unit-variance `f`, the maximal-correlation inequality for the Gaussian pair `(Z,Z')` gives `E[f(Z)f(Z')]<=rho`. Applying it coordinatewise gives `C_rho(h)<=m rho`. The equality case of that inequality again requires a first-chaos function. This derivation reaches the same result without summing the full chaos expansion coordinate by coordinate.

## Attempted counterexample

Take any nonlinear measure-preserving rearrangement of one Gaussian coordinate and use it as an output coordinate. Its Hermite expansion contains mass above the first chaos unless it agrees almost surely with a unit linear form. Step 6 then replaces some coefficient `rho` by a strictly smaller `rho^k`, so it cannot tie the linear optimum. This blocks the most direct nonlinear counterexample route.
