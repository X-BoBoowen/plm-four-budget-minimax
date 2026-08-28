# Counterexample and Boundary Audit

## Active attacks

1. **Public dictionary reveals the latent coordinate.** It reveals only the candidate list. The TV bound is between full-data mixtures after granting that list and therefore controls exhaustive coordinate/sign recovery. No ignorance premise is used.
2. **Treatment data identify the coordinate.** Any statistic of treatment, outcome, and covariates is a measurable test and is covered by the same joint TV bound. Componentwise distinguishability does not contradict mixture indistinguishability.
3. **The full propensity difference class is larger than a signed singleton set.** It is explicitly `gamma(sigma phi_j-sigma' phi_l)`. Its empirical supremum is at most `2gamma max_j|Z_j|`, and every difference is localized for `r>=rho`.
4. **A dangerous `N rho^4` term separates the targets.** The exact `ty` coefficient equals `Delta` under both labels. The complete Gram formula contains no omitted constant-channel term.
5. **The alternative changes the residual mean.** The alternative outcome conditional mean is defined as `Delta T`; hence `E[epsilon_Y|X,T]=0` exactly.
6. **Different components have different treatment variance.** `pi^2=gamma^2` for every sign-valued Walsh character, so `v=1-gamma^2` is common.
7. **The ceiling reverses the chi-square inequality.** `p=ceil(e^A)>=e^A`, so replacing `p` by `e^A` only increases the upper bound; the proof direction is correct.
8. **The estimator exploits a smaller intrinsic propensity radius.** The theorem lower-bounds the source class with a declared upper budget. The information experiment already includes all benefits of the true class; a smaller intrinsic radius does not invalidate membership or the TV lower bound.
9. **`F_mu` rather than `G_mu` should control stochastic complexity.** Equation (3.1) assigns complexity to `partial G`; using the finite size of `F_mu` would be a different model.
10. **The latent index is accidentally redrawn per observation.** Both priors are mixtures of tensor powers, not tensor powers of one-sample mixtures. The second moment and checker use one shared index/sign.

## Registered edge cases

- **`p=1`.** The formula becomes `H_N(K)-1` and grows when `N K` grows. This family would fail to prove the theorem; it confirms that the growing mixture is essential. The Core never sets `p=1`.
- **Small `n`.** At `n=1`, the frozen probability convenience bounds are not valid. The theorem is explicitly sufficiently-large-`n`, and `n>=4^16` is a valid concrete threshold.
- **`rho->0`.** On the Core sequence, `rho` tends to zero while `N rho^2=2n^{7/8}` diverges. Separation tends to zero but remains large relative to the parametric scale.
- **`rho=1/4`.** All probabilities, bounds, denominators, and `K_0<=2rho^2` remain legal; the exact checker covers this boundary.
- **`Delta=0`.** The reference law is legal and the second-moment formula persists, but target separation is zero. Le Cam correctly yields no positive target lower bound.
- **Same coordinate/equal signs.** Pair Gram entry is `(1+K)^N`.
- **Same coordinate/opposite signs.** Pair Gram entry is `(1-K)^N`.
- **Different coordinates.** Pair Gram entry is exactly one, independent of the signs.
- **Label swap.** TV is symmetric and componentwise target distance remains `Delta`; the threshold can be reversed.

## Search outcome versus proof

No counterexample survived the analytic checks. This sentence is not used as proof; the positive theorem rests on the explicit admissible family and inequalities.

## Most likely failure if the theorem were wrong

The first location to re-open would be the source's zero-stochastic-radius convention, because the printed formula has a formal `0/0` at exactly zero. The next locations would be the full-difference localized Rademacher supremum and the subtraction/normalization in the mixture second moment. P1 exposes and independently checks all three.
