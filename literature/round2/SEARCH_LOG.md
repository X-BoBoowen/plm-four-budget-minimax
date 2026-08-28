# Round 2 Search Log

**Search window:** 2026-08-09, after the D-0024 protocol freeze.  Discovery
snippets were never treated as evidence; dispositions use opened primary
records.  `SEARCH NON-RESULT` means only that the named routes did not close a
question.

## Coverage summary

| Front | Primary records inspected | Main venues/status | Access limitation | Pass-A disposition |
|---|---:|---|---|---|
| F01 long context | 5 | ICML 2025; ICLR 2026 | some appendix detail via arXiv | reject |
| F02 MoE routing | 8 | JMLR; ACL 2025; NeurIPS 2025; 2026 preprints/workshop | causal-audit work is non-archival; no local large-MoE run | deepen |
| F03 continual/edit/unlearning | 7 | AISTATS; ACL; ICML/NeurIPS; 2025--2026 preprints | full 2026 history-interface census incomplete | deepen |
| F04 privacy/extraction | 5 | ICLR/NeurIPS/SaTML 2025 | natural-record membership truth unavailable by design | reject |
| F05 PEFT/compression | 5 | ICLR 2024; COLT/ICML 2025 | hardware-specific Pareto claims not reproducible here | reject |
| F06 algorithmic reasoning | 5 | ICML/LoG 2022--2025 | 2026 proceedings coverage incomplete | reject |
| F07 mechanistic representations | 4 | ICLR/ICML 2025--2026 | rapidly moving preprint boundary | reject |
| F08 test-time adaptation | 5 | ICML 2020/2023; NeurIPS 2025 | parameterization-invariance search was targeted, not exhaustive | reject |
| F09 discrete generation/parallel decoding | 7 | ICML/NeurIPS 2025; ICLR/STOC 2026; preprints | two June 2026 records remain preprints | reject by collision |
| F10 data/curriculum/tokenization | 9 | JMLR/ALT; ICLR/NeurIPS 2025--2026; preprints | adjacent shuffling-SGD literature is broad | deepen |

There were **60 front-source inspections and 55 unique primary records** after
deduplicating cross-front neighbors.  The count is an audit trail, not a claim
of exhaustive coverage.

## Pass A query families

- F01: `length generalization sparsity`, `attention dispersion`, `position
  shift`, `recurrent state coverage`, `train short test long`.
- F02: `MoE routing specialization causal importance`, `load balancing scope`,
  `expert redundancy`, `counterfactual routing`, `geometry not expertise`.
- F03: `multistage unlearning path dependence`, `training history checkpoint`,
  `retrain equivalence`, `gradient/Hessian trace`, `continual editing collapse`.
- F04: `natural-data membership proof`, `black-box privacy audit`, `canary`,
  `alignment extraction`, `membership poisoning impossibility`.
- F05: `adaptive LoRA rank`, `quantized/sparse LoRA`, `rank-bit-sparsity
  allocation`, `hardware-aware PEFT`, `LoRA theory`.
- F06: `neural algorithmic reasoning test generalization`, `CLRS`, `latent
  algorithm representation`, `discrete reasoner`.
- F07: `SAE identifiability`, `feature splitting absorption`, `SAE evaluation`,
  `neuron basis circuits`.
- F08: `test-time adaptation failure`, `parameter dynamics`, `risk monitor`,
  `coordinate invariance`, `VLM TTA illusion`.
- F09: `masked diffusion parallel decoding`, `conditional marginal oracle`,
  `dependency-guided`, `token ordering`, `exact parallel sampling`.
- F10: `data mixing laws`, `curriculum learning rate decay`, `tokenization
  consistency`, `random reshuffling noncommutative Hessian`, `data order SGD`.

## Pass B and active-negative searches

### F02 / provisional R2-G01

Searches covered expert pruning proxies, routing-frequency/weight/activation
statistics, high- versus low-redundancy MoEs, balancing scope, geometry,
counterfactual equal-compute routes and causal steering.  Engmann et al.
directly close a generic “routing statistics predict expert importance” claim
in three high-redundancy models.  Yoon et al. directly study token-level
counterfactual route quality.  The residual is narrower: whether proxy validity
has a reproducible boundary as `k/E`, balance scope and redundancy change.
`SEARCH NON-RESULT`: no inspected source supplies that matched boundary.

### F03 / provisional R2-G02

Searches covered path-oblivious impossibility, SISA/checkpoint rollback,
historical gradients/Hessians, deletion privacy, overparameterized unlearning
and continual deletion.  Existing work supplies both impossibility and many
stored-history heuristics; this sharply raises collision risk.  `SEARCH
NON-RESULT`: the inspected set did not characterize the coarsest history
equivalence relation sufficient for a declared multistage training map.

### F10 / provisional R2-G03

Searches covered Luo et al.'s ICLR 2026 theory and appendices, convex curriculum
theory, finite-sum shuffling SGD, random reshuffling lower bounds, noncommutative
matrix products and 2025 least-squares error dynamics.  Luo et al.'s finite
construction has a scalar contraction/identity-Hessian update, so it explains
learning-rate exposure weighting but not noncommuting curvature.  Lok et al.
make noncommutative matrix products central to reshuffling dynamics, creating a
serious neighboring-community collision.  The surviving question is precisely
the equivalence or non-equivalence of these formulations, not generic
curriculum theory.

## Access and status notes

- OpenReview challenge pages were replaced by official proceedings, arXiv HTML
  or author-deposited primary records when possible.
- 2026 arXiv works are labeled preprints unless an accepted venue was visible.
- Engmann et al. is a non-archival ICML 2026 workshop paper; it is not described
  as an ICML main-track publication.
- Yu et al. is cited as a 2025 arXiv preprint; an ICLR submission copy does not
  establish acceptance.
- No failed query, access denial or absence of a result was used as novelty
  evidence.
