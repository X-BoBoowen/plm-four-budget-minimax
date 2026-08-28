# SOURCE-RESET-R3 Execution Source Ledger

## 1. Evidence rule

Only successful primary full-text readings support scientific fields. Locator
pages, search snippets, abstracts, failed downloads, and secondary pages are
recorded for audit but cannot qualify a lead. The global bibliography is not
modified.

## 2. Successfully read primary sources

### S3-FT03 — Li and Yan (2025)

- **Citation:** Gen Li and Yuling Yan. “O(d/T) Convergence Theory for Diffusion
  Probabilistic Models under Minimal Assumptions.” *Journal of Machine Learning
  Research* 26(292):1–55, 2025.
- **Official URL:** https://www.jmlr.org/papers/v26/25-0272.html
- **Full text:** https://www.jmlr.org/papers/volume26/25-0272/25-0272.pdf
- **Locators read:** Introduction pp. 1–4; setup pp. 4–5; Theorem 1 pp. 6–7;
  score-error discussion; intrinsic-dimension appendix.
- **Verified result:** DDPM TV error of order `d/T + epsilon_score` up to logs
  under finite first moment and averaged L2 score error; `k/T` refinement with
  carefully designed coefficients.
- **Lead result:** rejected. The source answers its stated central question;
  an end-to-end learned-score theorem is not stated as one exact residual lemma
  and would add a statistical/representation bridge plus a new falsifier.

### S5-FT09 — Robertson et al. (2025)

- **Citation:** Samuel Robertson, Thang D. Chu, Bo Dai, Dale Schuurmans, Csaba
  Szepesvári, and Jincheng Mei. “REINFORCE Converges to Optimal Policies with
  Any Learning Rate.” *Advances in Neural Information Processing Systems 38*,
  2025.
- **Official page:** https://papers.neurips.cc/paper_files/paper/2025/hash/17a84369cf6e2803101294b5d74dd92c-Abstract-Conference.html
- **Full text:** https://papers.neurips.cc/paper_files/paper/2025/file/17a84369cf6e2803101294b5d74dd92c-Paper-Conference.pdf
- **Locators read:** Algorithm 1 and Lemma 4.1 pp. 4–5; nonstationary reduction
  pp. 6–7; Lemma 5.1 and Theorem 5.2 pp. 8–9; conclusion p. 10; Theorems E.1–E.3
  pp. 31–34; additional experiments pp. 34–37.
- **Verified result:** with bounded rewards, finite tabular horizon, softmax
  parametrization, and any constant learning rate, every reachable state-action
  pair is visited infinitely often and REINFORCE converges almost surely; the
  appendix gives `O(log T/T)` average suboptimality only after an unspecified
  sufficiently large stopping time.
- **Verified phenomenon:** moderate constant learning rates outperform very
  small and excessively large rates; the latter have large variance, with the
  best point changing across ChainMDP, DeepSea, and CartPole.
- **Lead result:** qualified as `QL01`; exact residual is nonasymptotic,
  parameter-explicit control of the endogenous burn-in/stopping time.

### S1-FT10 — Guo et al. (2024)

- **Citation:** Tianyu Guo, Wei Hu, Song Mei, Huan Wang, Caiming Xiong, Silvio
  Savarese, and Yu Bai. “How Do Transformers Learn In-Context Beyond Simple
  Functions? A Case Study on Learning with Representations.” ICLR 2024.
- **Official page:** https://openreview.net/forum?id=ikwEDva1JZ
- **Author manuscript:** https://arxiv.org/abs/2310.10616
- **Full text read:** https://arxiv.org/pdf/2310.10616
- **Locators read:** Theorem 1 pp. 3–4; mechanism experiments pp. 7–9;
  conclusion pp. 9–10.
- **Verified result:** existence constructions implement a fixed idealized
  representation followed by in-context ridge regression; experiments on
  synthetic tasks display copying and representation-selection behavior.
- **Lead result:** rejected. The source explicitly identifies idealized
  synthetic representations as a limitation; it supplies no exact central
  lemma connecting the construction to natural data and no bounded direct
  falsifier for such a lemma.

## 3. Locator-only primary candidates — not scientific evidence

### S2-L01 — Contextures

- Runtian Zhai, Kai Yang, Burak Varıcı, Che-Ping Tsai, J. Zico Kolter, and
  Pradeep Ravikumar. “Contextures: Representations from Contexts.” ICML 2025.
- Official page: https://openreview.net/forum?id=4GZwFPzLgW
- Author manuscript locator: https://arxiv.org/abs/2505.01557
- Disposition: no successful full-text reading within the cap; cannot qualify.

### S4-L01 — Central Flows

- Jeremy M. Cohen, Alex Damian, Ameet Talwalkar, J. Zico Kolter, and Jason D.
  Lee. “Understanding Optimization in Deep Learning with Central Flows.” ICLR
  2025.
- Official page: https://openreview.net/forum?id=sIE2rI3ZPs
- Author manuscript locator: https://arxiv.org/abs/2410.24206
- Disposition: three full-text routes failed inside the cap; abstract and
  companion-page evidence cannot qualify the inferred shadowing lemma.

### S6-L01 — Perfectly Truthful Calibration

- Jason Hartline, Lunjia Hu, and Yifan Wu. “A Perfectly Truthful Calibration
  Measure.” COLT 2026, PMLR 336:3185–3223.
- Official page: https://proceedings.mlr.press/v336/hartline26a.html
- Disposition: PDF attempt failed; no complete residual lemma or natural
  witness may be inferred from the abstract.

## 4. Additional locator-only sources used to assess breadth

- “How Do Nonlinear Transformers Learn and Generalize in In-Context
  Learning?” ICML 2024: https://proceedings.mlr.press/v235/li24bn.html
- “Mitigating the Curse of Detail: Scaling Arguments for Feature Learning and
  Sample Complexity.” ICLR 2026: https://openreview.net/forum?id=Lexn2TAw59
- “Infinite-Dimensional Diffusion Models.” JMLR 2024:
  https://jmlr.org/papers/v25/23-1271.html
- “A Convergence Analysis of Adaptive Optimizers under Floating-point
  Quantization.” ICLR 2026: https://openreview.net/forum?id=wwP1SCACee
- “Outcome-Based Online Reinforcement Learning: Algorithms and Fundamental
  Limits.” NeurIPS 2025: https://openreview.net/forum?id=sYfIpZzojf
- “Two Fundamental Limits for Uncertainty Quantification in Predictive
  Inference.” COLT 2024: https://proceedings.mlr.press/v247/areces24a.html

These remained locators; none supplied a qualified-lead scientific field.

## 5. Lead accounting

- Qualified leads: `1/6`.
- Per-stratum qualified counts: S1 `0`, S2 `0`, S3 `0`, S4 `0`, S5 `1`, S6
  `0`.
- Qualified-lead tombstones: `0` because the sole lead automatically enters
  the card batch.
- Full-text-success evidence sources: `3`.
- Search non-hits or access failures provide zero novelty credit.

