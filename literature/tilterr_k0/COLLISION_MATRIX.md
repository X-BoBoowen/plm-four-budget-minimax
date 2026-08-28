# TILTERR-K0 collision matrix

| Source/object | Native input | Error measure | Quantifiers/assumptions | Conclusion | Relation to TILTERR-K0 |
|---|---|---|---|---|---|
| Moitra et al. 2026, Alg. 1/Lem. 3.3 | exact base score, linear reward | none | bounded clean support, all point/noise queries | exact tilted score and poly-time `W_2` sampler | **Directly falsifies frozen `t v` coefficient** |
| Chen et al. 2023 | approximate target scores | gridwise `L2(q_t)` | Lipschitz score or early-stopped bounded support | TV / projected `W_2` | Existing S1 sampler template after target error is controlled |
| Chen--Lee--Lu 2023 | approximate target scores | time-averaged `L2(p_t)` | second moment plus early stopping/smoothness | reverse KL | Existing integrated target-error template |
| Lee--Lu--Tan 2023 | approximate target scores | noise-scaled `L2(p_t)` | bounded support or smoothness | `W_2` / TV | Existing general-data sampler robustness |
| Liang et al. 2025 | target/training mismatch and DDPM | target-marginal mismatch/Fisher terms | finite moments, regular derivatives, bounded mismatch | accumulated KL bias | Close sampling-level ancestor; different native transfer problem |
| Zhu et al. 2026 | pretrained score, event, rollouts | dynamic h-correction error | event mass and global score regularity | end-to-end TV | Guided/adaptation robustness; different access and target |
| Generic importance weighting | base samples and density ratio | `E_p[L||e||^2]` | absolute continuity | exact covariate-shift risk | Completely absorbs transfer identity |
| Holder/Renyi duality | `L^{2r}(p)` and `L^q` ratio moment | exact dual norm | `r>1` | tilted `L2` upper | Completely absorbs positive norm bound |

## Direct-collision verdict

The primary terminal is not a subtle novelty collision: the named governing
source states a different theorem from the frozen target.  This is a
`FALSE TARGET` under Terminal C.

For the source-correct formula, no searched paper was used to claim exact
same-input novelty.  The residual conditioning result is nevertheless standard
importance-weighting/Holder mathematics, and the downstream target-error
sampler lift is supplied by existing theorems.  Search non-hit carries zero
novelty credit.

