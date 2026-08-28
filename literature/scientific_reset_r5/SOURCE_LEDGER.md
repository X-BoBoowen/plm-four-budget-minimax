# SCIENTIFIC-RESET-R5 Primary-Source Ledger

`FULLTEXT-VERIFIED` means the primary PDF body, assumptions, and theorem or
claim scope were inspected. It does not mean the paper was independently
re-proved.

| ID | Stratum | Primary source | Year/venue | Full-text fact used | Status |
|---|---|---|---|---|---|
| R5-S01 | S1 | Huang et al., *A Formal Framework for Understanding Length Generalization in Transformers* | ICLR 2025 | limit-transformer identifiability; learnable absolute PE; eventual rather than quantitative LG | FULLTEXT-VERIFIED |
| R5-S02 | S1 | Huang et al., *Transformers Provably Learn Chain-of-Thought Reasoning with Length Generalization* | NeurIPS 2025 | attention concentration tied to algebraic task structure | FULLTEXT-VERIFIED |
| R5-S03 | S1 | Izzo, Nichani & Lee, *Quantitative Bounds for Length Generalization in Transformers* | arXiv 2025 | quantitative finite/infinite precision simulation bounds | FULLTEXT-VERIFIED |
| R5-S04 | S1 | Zhou et al., *What Algorithms Can Transformers Learn?* | ICLR 2024 | RASP-L simplicity and empirical length generalization | FULLTEXT-VERIFIED |
| R5-S05 | S2 | Zhang et al., *Minimax Optimality of Score-based Diffusion Models* | ICML 2024 | time-dependent score MSE and TV sampling bounds without density lower bound | FULLTEXT-VERIFIED |
| R5-S06 | S2 | Reu et al., *To Smooth a Cloud or to Pin It Down* | UAI 2024 | neural score-approximation guarantees | FULLTEXT-VERIFIED |
| R5-S07 | S2 | Li et al., *On the Generalization Properties of Diffusion Models* | NeurIPS 2023 | separated-mode generalization degradation; backward ancestor | FULLTEXT-VERIFIED |
| R5-S08 | S2 | Dennehy et al., *Diffusion Models Recover Accurate Mixture Weights despite Score Function Insensitivity* | arXiv 2026 | DSSI, minimax separation, Gaussian-mixture weight recovery | FULLTEXT-VERIFIED |
| R5-S09 | S2 | Khelifa, Turner & Venkataramanan, *Diffusion Models Observe Only Gradients* | arXiv 2026 | Hodge decomposition; full score error is not intrinsic marginal-quality metric | FULLTEXT-VERIFIED |
| R5-S10 | S3 | Qiu et al., *Demons in the Detail* | ACL 2025 | micro-batch LBL suppresses domain specialization; global-batch LBL restores it empirically | FULLTEXT-VERIFIED |
| R5-S11 | S3 | Guo et al., *Advancing Expert Specialization for Better MoE* | arXiv 2025 | auxiliary balancing induces overlap; variance/orthogonality interventions | FULLTEXT-VERIFIED |
| R5-S12 | S3 | Puigcerver et al., *From Sparse to Soft Mixtures of Experts* | ICLR 2024 | native differentiable soft assignment architecture and failure context | FULLTEXT-VERIFIED |
| R5-S13 | S4 | Avdiukhin et al., *Embedding Dimension of Contrastive Learning and k-NN* | NeurIPS 2024 | tight dimension bounds for triplet comparisons | FULLTEXT-VERIFIED |
| R5-S14 | S4 | Wang, Zhang & Wang, *Do Generated Data Always Help Contrastive Learning?* | ICLR 2024 | augmentation-graph spectral gap in downstream bound | FULLTEXT-VERIFIED |
| R5-S15 | S4 | Tan et al., *Contrastive Learning Is Spectral Clustering on Similarity Graph* | ICLR 2024 | exact InfoNCE/spectral-clustering equivalence in declared model | FULLTEXT-VERIFIED |
| R5-S16 | S4 | Gui, Ma & Ma, *Multi-modal Contrastive Learning Adapts to Intrinsic Dimensions* | NeurIPS 2025 | optimized-temperature InfoNCE recovers intrinsic dimension | FULLTEXT-VERIFIED |
| R5-S17 | S5 | Wang et al., *A Theoretical Understanding of Self-Correction through In-context Alignment* | NeurIPS 2024 | self-examination rewards and transformer construction | FULLTEXT-VERIFIED |
| R5-S18 | S5 | Kumar et al., *Training Language Models to Self-Correct via Reinforcement Learning* | ICLR 2025 | intrinsic correction, correct-to-incorrect and incorrect-to-correct transitions | FULLTEXT-VERIFIED |
| R5-S19 | S5 | Yang et al., *A Probabilistic Inference Scaling Theory for LLM Self-Correction* | arXiv 2025 | affine accuracy recursion and convergence curve | FULLTEXT-VERIFIED |
| R5-S20 | S5 | Huang et al., *Large Language Models Cannot Self-Correct Reasoning Yet* | ICLR 2024 | intrinsic correction often degrades without external feedback | FULLTEXT-VERIFIED |

## Field-level collision signals

- `R5-S08` directly occupies a score-sensitivity quantity for mixture-weight
  recovery, including positive and minimax-negative results. A new local-flux
  name does not preserve a distinct theorem unless access and conclusion
  materially differ.
- `R5-S13`, `R5-S15`, and `R5-S16` jointly occupy embedding-dimension,
  spectral-graph, and intrinsic-dimension formulations of finite-dimensional
  contrastive geometry.
- `R5-S19` directly occupies an affine probabilistic dynamics model for
  multi-round self-correction; a two-state recurrence alone is not residual.
- `R5-S10` verifies the balancing-scope phenomenon but does not provide the
  exact conditional-variance decomposition or a population phase diagram used
  in R5-P04's proposed kernel.

## Post-signal primary leads (not full-text-counted)

| Lead | Access actually inspected | Consequence |
|---|---|---|
| Du et al., *RoPE Distinguishes Neither Positions Nor Tokens in Long Contexts, Provably* (arXiv:2605.15514) | primary abstract plus theorem snippet; PDF not opened because 20/20 cap was exhausted | direct/equivalent P01 collision; kill |
| Liu, *Rotary Positional Embeddings as Phase Modulation* (arXiv:2602.10959) | primary abstract; PDF not opened | adjacent explicit aliasing bound; supports P01 kill |
| Chen et al., *phi-Balancing for Mixture-of-Experts Training* (arXiv:2605.15403) | primary abstract; PDF not opened | adjacent population balance potential; no direct P04 phase-diagram collision established |
