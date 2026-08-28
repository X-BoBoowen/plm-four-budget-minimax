# Phase 2R6 Pairwise Distinctness Audit

## Scope

The generation pool contains one retained program, `R6-P01`.  Therefore there
are `1 choose 2 = 0` retained pairs.  Pairwise distinctness is vacuously
satisfied, but this file also records the anti-duplication checks against killed
nearby sketches so that a single program is not silently split into variants.

## Retained-to-killed family checks

| Compared object | ML problem | Native input | Mathematical object | Main theorem | Central bridge | Kernel | Negative branch | Closest community | Finding |
|---|---|---|---|---|---|---|---|---|---|
| R6-P01 vs R6-RS02 | scaling exponent vs class-geometry attractor | regression design/optimizer vs labeled classifier/update | preconditioned spectral measure vs class-Gram dynamics | exponent/prefactor boundary vs collapse iff | resolvent regular variation vs quotient Lyapunov dynamics | two-block spectral family vs K=3 UFM | indistinguishable exponent fits vs noncollapse attractor | scaling-law/RMT vs neural-collapse optimization | distinct objects; RS02 killed independently |
| R6-P01 vs R6-RS03 | optimizer scaling vs continual retention | one-task scaling sweep vs sequential task batches | effective spectrum vs transported gradients | asymptotic rate boundary vs finite-path forgetting | sample-dependent resolvent vs curvature transport | proportional blocks vs two-task dynamics | source-alignment pair vs catastrophic-forgetting pair | random matrices vs continual learning | distinct; no shared bridge |
| R6-P01 vs R6-RS07 | optimizer scaling vs PEFT regime | full/random-feature preconditioner vs LoRA factors | spectral tail vs factor balance | exponent/prefactor vs lazy/feature boundary | resolvent tail vs representation drift | two-block covariance vs rank-one LoRA | exponent indistinguishability vs instability | scaling laws vs PEFT dynamics | distinct; RS07 is not a special case of P01 because P01 freezes features |

## No portfolio-padding finding

- `R6-P01` was not split into separate GD/natural-gradient/Muon cards; these are
  regimes of one theorem.
- Commuting `K1` and noncommuting `K2` are nested parts of one decision-changing
  kernel, not separate Programs.
- Width, data and compute exponents were not turned into separate Programs.
- The neural-collapse sketch was killed rather than retained as an
  “optimizer-effects” companion.

**Disposition:** `ONE DISTINCT UNRANKED PROGRAM; NO DUPLICATE FAMILY`.
