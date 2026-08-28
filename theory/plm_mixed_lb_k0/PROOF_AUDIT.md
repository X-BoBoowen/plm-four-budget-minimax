# Independent Proof Audit

Status: `CORE CERTIFICATE AUDITED; NO MIRROR CLAIM`.

## 1. `p=1,k=1`

With `p=1`, the exact chi-square is `H_N(K_z)-1`, which grows exponentially when `N rho^2` grows. Thus one public direction is distinguishable and cannot certify the theorem. This expected failure verifies that the finite fuzzy mixture, not a single component, is essential. The frozen Core uses `p=ceil(exp(4N rho^2))` and `k=1`.

## 2. `rho^2 asymp n^-1/2`

Then `N rho^2` is of order `sqrt(n)`, so the certified TV bound still vanishes. The target is of parametric order and the optional-range statement remains valid.

## 3. `rho=n^-1/16`

`N rho^2=2n^(7/8)` diverges, `Delta=n^-1/8/64`, and the old `rho^3` term is `n^-3/16`. The improvement ratio diverges as `n^(1/16)`.

## 4. Approximation radius not attained

The source needs only an upper radius. The frozen class happens to contain functions at norm `rho`, so no equality assumption is hidden. All membership arguments use `<=rho`; nonattainment in another legal class would not invalidate the minimax lower bound witnessed by this class.

## 5. Stochastic radius smaller than `rho`

The direct certificate establishes the required inequality at budget coordinate `rho`; it does not assert that `rho` is the smallest critical radius. A strictly smaller intrinsic radius is legal because `H_n` is defined by upper guarantees.

## 6. Public class access

The estimator knows both finite classes and their rule. The Le Cam infimum is over all estimators with that knowledge. No hidden-class argument appears.

## 7. Latent support collision

If distinct Walsh coordinates agree on sampled covariates, this can only make support recovery harder. The exact calculation integrates the actual Walsh evaluations and uses only orthonormality; it does not assume distinct empirical columns.

## 8. Zero outcome stochastic error

`partial G_mu={0}`, so its localized complexity is identically zero. The finite size of `F_mu` is irrelevant because the source stochastic budget is assigned through `G_mu`, not through `F_mu`.

## 9. Exact propensity approximation

`F_pi=G_pi` component by component. There is no approximation residual or inaccessible best approximant.

## 10. Constant treatment-residual variance

`Var(T|X)=1-gamma^2` exactly. It is independent of `X`, `j`, `sigma`, and the mixture label.

## 11. Bounded observations

`T,Y` are binary. For `rho<=1/4`, all conditional probability parameters are in `[-1,1]`; all source numerical bounds are satisfied.

## 12. Identical class descriptions

Both priors use the same `F_mu,G_mu,F_pi,G_pi`, `p`, Walsh dictionary, weights, covariate law, and residual grammar. Only the latent nuisance/target component differs.

## 13. Absolute-risk conversion

The threshold test gives an expected `L1` lower bound directly. No MSE, Jensen, or root-risk conversion is used.

## 14. Null/alternative label swap

Swapping labels exchanges `b_0` and `b_1` and leaves TV symmetric. Componentwise target distance remains `Delta`; the Le Cam inequality is unchanged.

## 15. Mixture support-overlap extremes

The chi-square enumeration separates `j!=j'` (exact contribution one) from `j=j'`; within the latter it averages equal and opposite signs exactly. Both zero-overlap and full-overlap extremes are therefore included.

## Quantifier audit

The lower prior is a subset of one common `P(F_mu,F_pi)`. The outer supremum in `m` may select this class pair, and the inner estimator sees its public descriptions. Dimension is fixed at `d=1`; only the finite dyadic resolution and `n`-dependent classes grow, which is allowed by the source's `H_n` formulation.

## Most likely failure location if the Core theorem were false

The most plausible location would be a mismatch between the source's zero-critical-radius convention and `G_mu={0}`, or an incorrect localized-complexity quantifier for `G_pi`. Both were independently checked against Appendix A.1/Equation (3.1): singleton classes are the source-sanctioned zero boundary, and the propensity inequality is proved for every `r>=rho`. The next most plausible location would be a missing mixture cross term, but the exact `4p^2` enumeration includes all coordinate/sign pairs and uses no truncation.

## Audit verdict

No material proof obligation remains inside the bounded Core kernel. The result is a theorem signal, not a completed paper proof or novelty claim.
