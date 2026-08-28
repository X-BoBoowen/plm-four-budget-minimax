# Frozen Primary Route

Freeze time: `2026-08-23T21:05:35.0376517+08:00`.

This is the only positive route.

1. Certify the K5 three-point channel from its displayed probabilities:
   positivity, normalization, conditional means `+/- z eta`, and identical
   residual variance `v0`.
2. Certify both outcome Bernoulli channels, conditional-mean PLM identities,
   all envelopes, and the exact inequalities `eta<=b`, `gamma<=a`,
   `kappa<=a`.
3. Derive the six raw masses.  Write
   `p_tau(z eta)=alpha_tau+z xi_tau`; prove the sign-averaged common reference
   `Q(tau,r)=1/2(alpha_tau+r xi_tau gamma/A)` and the atomwise condition
   `Delta alpha_tau tau=xi_tau(kappa+gamma)`, treating `tau=0` separately.
4. G1: derive the centered likelihood coefficients
   `h0=(xi+r alpha c)/(alpha+r xi c)` and
   `h1=(r alpha k-xi(1+r d_tau))/(alpha+r xi c)`, obtain a denominator
   lower bound and explicit `K0,K1<=C_rho(a^2+b^2)`.
5. G2: independently multiply raw masses, divide by `Q`, and compute the
   same-coordinate/same-sign, same-coordinate/opposite-sign, and
   off-coordinate Gram entries.  Do not cite G1's final kernel formula.
6. Require exact G1/G2 compatibility.  Average uniformly over the `2p`
   latent pairs inside each label, tensorize for `N` observations, and use
   the frozen `p` and exponent `64` to bound both chi-square divergences to
   `Q^N` and their total-variation distance.
7. Convert target separation `Delta` into expected-L1 minimax risk through a
   written Le Cam inequality respecting `sup_Gamma inf_delta sup_P`.
8. Close `a^2+b^2<q` and `n<16` using only the certified K6 native `q`
   lower.  Distinct hard priors enter as lower bounds on the same minimax
   number and are combined only by maximum, never by adding Bayes risks.

The route succeeds only if every analytic, model, testing, all-`n`, and
collision gate passes.  “Analogous to K6/K7,” a program pass, a numerical
non-hit, or a search non-hit is insufficient.
