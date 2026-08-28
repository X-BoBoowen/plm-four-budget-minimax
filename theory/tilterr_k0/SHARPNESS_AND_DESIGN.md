# Sharpness and ML design audit

## What is sharp (`EXACT PROOF`)

For the source-correct map:

1. The base-`L2` to tilted-`L2` operator norm equals `ess sup L`, not merely an
   upper bound.  It is infinite for every positive noise level and nonzero
   reward.
2. The `L^{2r}` factor is the exact dual norm
   `(E L^q)^{1/q}=exp(D_q/r)`.
3. For `p=delta_0`, the Gaussian reward/noise factor
   `exp(sigma^2||v||^2/[2(r-1)t^2])` is exact, proving that its blow-up cannot
   be removed from a distribution-uniform `L^{2r}` statement.
4. Pointwise error is preserved exactly by the source-correct translation.

For the frozen map, the zero-error certificate is sharp enough: there is an
unavoidable deterministic bias `a v` caused solely by the wrong coefficient.

## Natural error measures

- **Target-noised `L2`:** exactly the premise used by robust sampler theorems;
  it removes the change-of-measure problem by measuring the needed object.
- **Shifted/tilted base loss:**
  `E_{p_sigma}[L_{sigma,v}||e||^2]`; this is exactly target score error and is
  observable only if the weighting/normalizer is controlled.
- **Base `L^{2r}`:** sufficient through the exact Renyi condition number, but
  may require exponentially small error near high noise/reward.
- **Pointwise error:** stable under the correct translation but much stronger
  than standard score-matching guarantees.

## ML interpretation

The mathematically correct diagnostic is:

> Base-forward `L2` score accuracy alone does not control linear-reward-tilted
> score accuracy; the exact transfer is governed by the exponential-tilt
> likelihood ratio, or by its Renyi moments under stronger base norms.

That statement is useful as an audit principle, but here it is only standard
change-of-measure mathematics.  The frozen source-derived theorem is false,
and the corrected version has no nontrivial sampler lift beyond existing
robust DDPM results.

## Gate consequence

The sharp operator boundary cannot become a positive kernel signal because:

- the frozen target is wrong;
- the only legal sampler route fails before substitution;
- the corrected substitution is one Holder inequality plus an existing
  target-marginal sampler theorem;
- no sampling lower bound was proved.

No candidate paper story, pre-Idea, successor, or quadratic extension is
created.

