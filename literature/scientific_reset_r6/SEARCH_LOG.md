# SCIENTIFIC-RESET-R6 Search Log

## Accounting

- Search window: after the immutable freeze at `2026-08-12T12:31:15.2272774+08:00`.
- Frozen search semantics used: **31 / 42**.
- Successful independent primary full texts: **24 / 24**.
- Per-stratum successful reads: S1 `3`, S2 `5`, S3 `4`, S4 `4`, S5 `4`, S6 `4`; no stratum exceeds five.
- Deep-audit incremental full texts: `0 / 15`. The sources already read were sufficient to field-compare every Program that passed G0--G3.
- Distinct failed retrieval routes: **15 / 36**. A failed route consumed no full-text credit and no scientific credit.
- No paper used more than three retrieval routes. Abstracts and snippets were discovery aids only; every credited source was read through a primary PDF or a full arXiv HTML rendering.

## Frozen search semantics actually instantiated

1. inference-time scaling adaptive branching verifier dependence 2024--2026;
2. verifier-guided tree-search scaling flaws;
3. inference search width/depth and correlated branches;
4. efficient tree search with process reward and KV sharing;
5. query-aware KV-cache retention long-context generation;
6. query-agnostic KV compression and cache reuse;
7. retrieval-head selective retention;
8. head-level cache allocation for retrieval and reasoning;
9. refreshable versus irrevocable KV eviction;
10. current 2026 query-visibility audits;
11. transformer length generalization formal frameworks;
12. transformer algorithm composition limits;
13. chain-of-thought length extrapolation and state tracking;
14. induction-head composition and shared bridge subspaces;
15. learned state reuse in recurrent/looped transformers;
16. curriculum order and nonlinear feature learning;
17. LLM-pretraining curricula and latent training phases;
18. learning-rate/data-order interaction;
19. early alignment in two-layer ReLU networks;
20. feature activation order under small initialization;
21. classifier-free guidance dynamics and rare-mode distortion;
22. training-free diffusion guidance optimization theory;
23. state-dependent/feedback guidance;
24. linear-to-nonlinear CFG mechanism analyses;
25. diffusion-guidance fixed-point and path formulations;
26. adapter composition with input-dependent routing;
27. model-merging interference at the neuron/activation level;
28. task arithmetic Jacobian interference;
29. modular identifiability and compositional generalization;
30. current 2025 guidance-theory proceedings mirrors;
31. current 2026 primary preprints matching the frozen strata.

The meanings above were fixed by `FRONTIER_FRAME.md`; wording variants and venue/domain filters were retrieval routes, not new scientific questions.

## Failed routes

| Stratum | Failed route | Recovery/status |
|---|---|---|
| S2 | RocketKV PMLR PDF | raw-repository route also failed; paper not credited |
| S2 | RocketKV raw repository PDF | no third route used; paper not credited |
| S2 | HeadKV OpenReview challenge | recovered from official ICLR proceedings PDF |
| S3 | NeurIPS CoT proceedings PDF | recovered from full arXiv version |
| S3 | PNAS composition DOI rendering | recovered from full arXiv version |
| S3 | looped-transformer ICLR PDF | not recovered; paper not credited |
| S4 | ICLR OpenReview route for Luo et al. | recovered from full arXiv/ICLR-version PDF |
| S5 | masked-CFG arXiv PDF | too large/unreadable; not credited |
| S5 | classifier-centric CFG arXiv PDF | internal fetch failure; not credited |
| S5 | arXiv:2406.08070 PDF | internal fetch failure; not credited |
| S5 | CFG++ official ICLR paper click | internal fetch failure; not credited |
| S5 | APG official ICLR paper click | internal fetch failure; not credited |
| S5 | Feedback Guidance proceedings PDF | size failure; recovered through full arXiv HTML |
| S5 | CFG Mechanisms proceedings PDF | size failure; recovered through full arXiv HTML |
| S5 | duplicate proceedings mirror for the two 2025 papers | same size failures; not counted as new sources |

## Budget stop

The frontier read budget reached exactly 24 and was stopped. No source was added to make a stratum look balanced, and search non-hit was never treated as evidence of novelty.

