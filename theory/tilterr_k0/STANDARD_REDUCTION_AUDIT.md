# Standard-reduction audit

## Reduction map

| Candidate contribution | Exact reduction | Disposition |
|---|---|---|
| Translated error law | Exponential tilting plus a change of variables | Standard |
| Base `L2` no-go | Norm of multiplication by `L`; equals `ess sup L` | Standard |
| Base `L^{2r}` upper | Holder duality; equivalently Renyi divergence | Standard |
| Pointwise stability | Translation invariance of supremum norm | Standard |
| Sampler lift after correction | Substitute target-marginal error into Chen et al. | Existing theorem template |
| Generic mismatch bias | Covered structurally by Liang et al. 2025 | Neighboring existing theorem |
| Frozen coefficient | Contradicted by source Algorithm 1/Lemma 3.3 | False target |

## Absorption tests

- **Importance weighting / covariate shift:** completely absorbs the operator
  statement.  The controlling density ratio is explicit.
- **Holder / Renyi:** completely absorbs the `L^{2r}` positive statement in
  one functional-analytic step.
- **Girsanov/path KL:** robust DDPM proofs already turn target-forward score
  error into path/output error.  TILTERR-K0 adds no new path inequality.
- **Score mismatch:** Liang et al. already give an accumulated target-marginal
  mismatch-to-KL theory, albeit under different regularity and discrete
  mismatch definitions.
- **Guided/adapted diffusion:** Zhu et al. propagate an approximate dynamic
  Doob correction to an end-to-end TV guarantee, but use event conditioning,
  rollout access, and additional smoothness.  It is not the same native input,
  yet it further reduces the plausibility that a generic error-propagation lift
  is itself novel.
- **Direct source check:** the governing paper's exact linear score constant is
  `v/t`; no notation convention turns it into `t v` under the frozen noising
  definition.

## Verdict

Even ignoring the false target, the proved conditioning facts are below the
paper-level bar without a nonstandard sampler consequence.  The actual frozen
target independently triggers Terminal C.

