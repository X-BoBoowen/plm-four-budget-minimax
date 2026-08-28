# TILTERR-K0 search log

## Governance

- Search opened after protocol freeze.
- Cutoff: `2026-08-12T23:59:59+08:00`.
- Budget: at most 10 new primary full texts, excluding the governing source.
- Used: 5 new primary full texts.
- Search non-hit is recorded as zero evidence and never supports novelty.

## Queries and dispositions

Searches were run between `2026-08-12T17:13+08:00` and
`2026-08-12T17:34+08:00` against official PMLR, ICLR/OpenReview, and arXiv
records.  Query families included:

1. `"Sampling is as easy as learning the score" Chen 2023`;
2. `diffusion sampling approximate score L2 theorem reverse SDE`;
3. `reward guided diffusion imperfect score theorem distribution shift`;
4. `guided diffusion reward imperfect score theoretical guarantee`;
5. `score-mismatched diffusion models zero-shot conditional sampler`;
6. `Training-Free Adaptation diffusion Doob h-transform`;
7. `Holderrieth 2025 linear tilt diffusion score identity`;
8. `importance weighting score error exponential tilt Renyi`.

## Full-text intake

| ID | Primary full text | Why read | Count |
|---|---|---|---:|
| G0 | Moitra, Risteski, Rohatgi 2026 | governing source; all named sections and proof | excluded |
| S1 | Chen et al. 2023 | sampler theorem used by governing source | 1 |
| S2 | Chen, Lee, Lu 2023 | averaged target-marginal `L2` to reverse-KL | 2 |
| S3 | Lee, Lu, Tan 2023 | bounded-support `L2` DDPM `W_2`/TV | 3 |
| S4 | Liang et al. 2025 | general target/training score mismatch and bias | 4 |
| S5 | Zhu et al. 2026 | reward/event adaptation error propagated to TV | 5 |

Each paper's relevant theorem, assumptions, error measure, conclusion, and
proof mechanism was read from the primary full text.  Abstract-only hits such
as iterative tilting, generic classifier-free guidance, discrete diffusion,
and empirical reward fine-tuning were not used for theorem claims and do not
consume a full-text slot.

## Search outcome

No exact prior theorem was used to claim a novelty clearance.  More
importantly, the governing source itself falsifies the frozen coefficient.
The corrected error-transfer statements are absorbed by standard
change-of-measure/Holder mathematics and existing target-marginal sampler
theorems.

