# Falsifier-First Audit

Status: `NO FATAL FALSIFIER; POSITIVE CERTIFICATE SURVIVES`.

No item below treats a search non-hit as proof. Each nonfatal verdict is tied to an explicit certificate.

## F1. Does `s=0` disclose the outcome direction? — NOT FATAL

The public class discloses the full Walsh dictionary but not the latent `(j,sigma)`. `G_mu={0}` does not provide an outcome fit. More importantly, the exact mixture-TV bound already allows the estimator arbitrary use of the public class and all `N` tuples. Hence “support cannot be recovered” is not assumed; recoverability sufficient to test the labels would contradict the certified TV bound.

## F2. Can `b=0` and `t<=rho` hold in one class? — PASS

`F_pi=G_pi` makes approximation exact. The direct localized Rademacher calculation in `BUDGET_CERTIFICATE.md` gives the stochastic upper guarantee `rho`. No informal sparse-class rate is used.

## F3. Does `Delta beta` break outcome-residual centering? — PASS

The alternative conditional law is defined with mean `Delta T`. Therefore `epsilon_Y=Y-Delta T` has zero conditional mean by construction. The target shift is not implemented by relabeling a fixed law.

## F4. Is treatment-residual variance still constant? — PASS

For binary treatment, `Var(T|X)=1-pi(X)^2`. Since `pi=sigma gamma phi_j` and `phi_j^2=1`, this equals the common scalar `1-gamma^2` under every component.

## F5. Does boundedness force separation below `rho^2`? — NO

All conditional means remain below `rho+Delta<1`, while the componentwise target separation is exactly `Delta=rho^2/64`. Thus boundedness costs only a fixed constant.

## F6. Can public classes reveal the latent support directly? — NOT FATAL

The estimator knows all `2p` possible directions. For `p=ceil(exp(4N rho^2))`, class listing does not identify the selected member. The exact fuzzy-mixture divergence is computed after granting this knowledge and bounds every measurable test, including exhaustive support search.

## F7. Is there a low-order moment separator? — NO

Both labels have `E[TY|X]=Delta`; after sign mixing, both have zero conditional `T` and `Y` means. Their one-sample mixtures are exactly the same `Q_Delta`. The first difference occurs only in repeated-sample dependence through the shared latent index.

## F8. Is there an unavoidable `n rho^4` or larger divergence term? — NO

The constant `ty` channel is matched exactly. The full remaining divergence is the closed form `(H_N(K_z)-1)/p`. Although its diagonal component contains `exp(O(N rho^2))`, the same construction supplies `p=exp(4N rho^2)` orthogonal coordinates, yielding exponentially vanishing chi-square. No Taylor cancellation is invoked.

## F9. Does known theory give uniform `o(rho^2)` risk? — NO SOURCE-BACKED FALSIFIER

Appendix A.1 gives an upper of order `rho^2` on this face. The July 2026 TAME terms also reduce to order `rho^2`, not `o(rho^2)`. The targeted collision audit found no same-model estimator with a smaller uniform rate. This non-hit is not positive evidence; the positive evidence is the finite Le Cam certificate.

## Strongest attempted attack

The strongest attack is that the propensity dictionary size needed to hide the outcome direction might force its critical radius above `rho`. The frozen amplitude `gamma=rho/64` defeats this attack without changing the target order: `Delta=gamma*rho=rho^2/64`, while the direct complexity ratio is at most `(2 alpha sqrt(18)/3)rho<rho`.

## Verdict

None of the nine falsifiers invalidates the experiment. Budget realization, target shift, and mixture closeness are all consequences of the same `(J,Sigma)` design.
