# SOURCE-RESET-R3 Search and Budget Log

## 1. Frozen accounting conventions

- Discovery semantic IDs: `D01`–`D18`; all were executed once in order by
  stratum.
- Exact-title queries used only to recover a manuscript locator after an
  access failure are syntax-level locator adjustments to the same semantic ID,
  not new discovery formulations.
- Collision IDs `C1A`–`C3B` were not used during discovery.
- Full-text attempts `FT01`–`FT12` include every failure.

## 2. Discovery formulations executed

| ID | Frozen semantic purpose | Principal locators returned | Disposition |
|---|---|---|---|
| D01 | Transformer/ICL explicit limitation or unresolved lemma | Guo et al. ICLR 2024; Abernethy et al. ALT 2024 | Guo taken to full text; ALT venue ineligible |
| D02 | Transformer/ICL assumption removal with positive consequence | Li et al. ICML 2024; nonlinear-regression and recall submissions | no source-explicit one-bridge residual located |
| D03 | Repeated ICL phenomenon lacking characterization | information-removal, hierarchical-circuit, latent-variable locators | empirical/synthetic locators only |
| D04 | Foundation representation/scaling explicit limitation | Rubin et al. ICLR 2026; Contextures ICML 2025 | Contextures selected for attempted reconstruction |
| D05 | Representation/scaling assumption removal | Contextures; feature-learning dynamics locators | no successfully read residual theorem |
| D06 | Repeated representation/scaling phenomenon | bootstrapped saturation; omnimodal scaling | large-compute empirical dependence or no structural lemma |
| D07 | Diffusion explicit limitation/unresolved lemma | Li–Yan JMLR 2025 | taken to full text |
| D08 | Diffusion assumption removal with positive consequence | infinite-dimensional diffusion; score expressiveness | existing complete results or noneligible venue locator |
| D09 | Repeated generative phenomenon | diffusion geometry; DiffCLF; query-lower-bound workshop | no eligible exact central lemma confirmed |
| D10 | Optimization/normalization explicit limitation | continuous-time Adam; FP-quantized adaptive optimization | source residual not reconstructed within full-text budget |
| D11 | Optimization assumption removal | generalized-smooth error feedback; stochastic-environment Adam | no one-bridge complete lead confirmed |
| D12 | Repeated optimization dynamics phenomenon | central flows; low-memory Adam; optimal-norm scaling | central flows selected for attempted reconstruction |
| D13 | RL explicit limitation/unresolved lemma | information-structure RL; outcome-based RL | principal questions already substantially resolved |
| D14 | RL assumption removal | arbitrary-rate REINFORCE; online sample complexity | REINFORCE taken to full text and qualified |
| D15 | Repeated sequential phenomenon | ranking feedback; reward selection; RL learning-rate bowl | only REINFORCE supplied full-text theorem and witness |
| D16 | UQ/calibration explicit limitation | calibrated inference; calibration semantic map | no exact eligible residual reconstructed |
| D17 | UQ assumption removal | T-Cal ancestor; truthful calibration | truthful-calibration PDF attempted |
| D18 | Repeated robustness/generalization phenomenon | robust superalignment; calibrated VLM tuning | empirical/GPU dependence or no central lemma |

All 18 discovery semantics were consumed. Discovery formulations used: `18/18`.

## 3. Syntax-only locator adjustments

The following exact-title lookups did not change discovery semantics:

- D01: Guo et al. arXiv manuscript locator `2310.10616`.
- D04/D05: Contextures arXiv locator `2505.01557`.
- D12: Central Flows arXiv locator `2410.24206`.
- D14: official NeurIPS paper-file locator for Robertson et al.

## 4. Primary full-text attempts — binding cap reached

| FT | Source | Access point | Outcome | Scientific evidence? |
|---|---|---|---|---|
| FT01 | Guo et al., ICLR 2024 | OpenReview PDF | browser challenge | no |
| FT02 | Contextures, ICML 2025 | OpenReview PDF | HTTP 429 | no |
| FT03 | Li–Yan, JMLR 2025 | JMLR PDF, 55 pp. | success | yes |
| FT04 | Central Flows, ICLR 2025 | OpenReview PDF | browser challenge | no |
| FT05 | Robertson et al., NeurIPS 2025 | OpenReview PDF | browser challenge | no |
| FT06 | Hartline–Hu–Wu, COLT 2026 | PMLR-linked PDF | fetch/internal error | no |
| FT07 | Central Flows | author companion PDF | HTTP 404 | no |
| FT08 | Contextures | OpenReview attachment | browser challenge | no |
| FT09 | Robertson et al., NeurIPS 2025 | NeurIPS proceedings PDF, 44 pp. | success | yes |
| FT10 | Guo et al., ICLR 2024 | author arXiv PDF, 30 pp. | success | yes |
| FT11 | Central Flows | arXiv PDF | fetch rejected: 42,262,612-byte content too large | no |
| FT12 | Central Flows | arXiv HTML | HTTP 404 | no |

- Attempts consumed: `12/12`.
- Successful full-text readings: `3`.
- Failed attempts: `9`; none was replaced.
- Remaining full-text budget for collision: `0`.

## 5. Qualified-lead assessment

### QL01 — Quantitative burn-in for arbitrary-rate REINFORCE

All ten lead conditions are present in the Robertson et al. full text:

1. exact theorems: Lemma 4.1, Lemma 5.1, Theorem 5.2, Theorem E.3;
2. native finite-horizon tabular RL;
3. source experiments show learning-rate-dependent bowl behavior and large-rate
   variance;
4. exact residual lemma: parameter-explicit high-probability control of the
   unspecified “large enough” burn-in/stopping time underlying Theorem E.3;
5. paper-scale consequence: a genuine finite-sample, gap/step-size-dependent
   characterization of unmodified REINFORCE;
6. one bridge: nonasymptotic endogenous exploration under softmax
   self-reinforcement;
7. finite two-arm/two-stage history-tree falsifier is plausible;
8. no historical exact-lineage resurrection;
9. proof and falsifier are CPU/symbolic, not GPU-dependent;
10. full theorem, section, appendix, and proceedings locators are available.

### Rejected candidate assessments

- `RL-S1-01` Guo et al.: fails conditions 3, 4, 5, and 7; source itself calls
  the representations idealized and synthetic.
- `RL-S2-01` Contextures: failed full-text evidence; cannot assess conditions
  4–7.
- `RL-S3-01` Li–Yan: fails conditions 4–7; the paper resolves its stated
  question and does not isolate one end-to-end residual bridge.
- `RL-S4-01` Central Flows: failed all admissible full-text routes; cannot
  support conditions 4–7 from an abstract.
- `RL-S6-01` truthful calibration: failed full-text evidence; cannot assess
  conditions 4–7.

Qualified leads: `1`; rejected candidate locators: `5`; qualified tombstones:
`0`.

## 6. Discovery stop

The 12-full-text cap is binding. No parser/access failure is replenished. The
sole qualified lead must enter the simultaneous batch; no further discovery is
authorized.
