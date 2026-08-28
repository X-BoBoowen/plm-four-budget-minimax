# TILTERR-K0 primary-source ledger

## G0 — Governing source

**Moitra, Risteski, Rohatgi (COLT 2026), _Steering diffusion models with
quadratic rewards: a fine-grained analysis_.**

- Official metadata: PMLR 336, pages 5188--5209, 2026.
- Full-text SHA-256:
  `24C4840DAEE2FCBD49F064C8AF15B5CF4D9ADA6BF0D5360614AE36ACA78D77DF`.
- Inspected: Assumptions 2.2--2.3, Theorem 2.4, Algorithm 1, Theorem 3.2,
  Lemma 3.3 and proof, conclusion, surrounding related work.
- Native input: exact score queries for every point/noise plus bounded-support
  radius and reward.
- Exact result used: Algorithm 1/Lemma 3.3 use `v/t`, not `t v`.
- Limitation: learned-score error is explicitly left open.
- Field verification: title/authors/year/volume/pages agree between PMLR HTML,
  PMLR BibTeX, and official PDF title page/reference data.

## S1 — Robust DDPM under target-marginal L2 error

**Chen, Chewi, Li, Li, Salim, Zhang (ICLR 2023), _Sampling is as easy as
learning the score: theory for diffusion models with minimal data
assumptions_.**

- Full-text SHA-256:
  `03F7C302EF183407843DEE3BBE90B7F10AFCB3B7CDE8C6AC8171CAA6E9784111`.
- Inspected: score matching definition; Assumptions 1--3; Theorem 2;
  compact-support Corollaries 3--5; path-KL/Girsanov mechanism.
- Error measure: at every grid time,
  `E_{q_t}||s_t-grad log q_t||^2 <= epsilon_score^2` under the target forward
  marginal.
- Conclusion: TV error contains `epsilon_score sqrt(T)` under Lipschitz scores;
  early stopping/projection yields polynomial bounded-support `W_2` sampling.
- Difference: does not transfer error from a separately tilted base law.
- Field verification: authors/title/year agree among the full text, arXiv
  2209.11215, official OpenReview record, and DBLP ICLR record.

## S2 — Averaged target-marginal L2 error

**Chen, Lee, Lu (ICML 2023), _Improved Analysis of Score-based Generative
Modeling: User-Friendly Bounds under Minimal Smoothness Assumptions_.**

- PMLR 202:4735--4763; full-text SHA-256:
  `53A37FF9697C7C0F2441CC304A5CA7D034FE34048CFA969EC1FFA0F33B942FAF`.
- Inspected: Assumptions 1--3; Theorems 2.1, 2.2, 2.5; discretization and
  score-error terms.
- Error measure: weighted average over target forward marginals,
  `(1/T) sum h_k E_{p_{t_k}}||score error||^2 <= epsilon_0^2`.
- Conclusion: reverse-KL bounds with a `T epsilon_0^2` contribution, under
  early stopping or score smoothness.
- Difference: target-marginal premise; no linear-reward base-to-target
  conditioning theorem.
- Field verification: metadata agrees between PMLR HTML, PMLR BibTeX, and PDF.

## S3 — General bounded-support diffusion sampling

**Lee, Lu, Tan (ALT 2023), _Convergence of score-based generative modeling for
general data distributions_.**

- PMLR 201:946--985; full-text SHA-256:
  `8CC6299796A882B83D86EE9CF60F7FEAF10B63FA4FE219E1E8CCAC72A4C85B7A`.
- Inspected: Assumptions 1--4; Theorems 2.1--2.3; detailed Theorems 7.2--7.3.
- Error measure: target-forward `L2`, with noise-dependent allowance.
- Conclusion: polynomial `W_2`/TV guarantees for bounded-support or smooth
  targets after early stopping/discretization.
- Difference: no reward tilt transfer and no base-distribution error premise.
- Field verification: metadata agrees between PMLR HTML, PMLR BibTeX, and PDF.

## S4 — General score mismatch

**Liang, Ju, Liang, Shroff (ICLR 2025), _Theory on Score-Mismatched Diffusion
Models and Zero-Shot Conditional Samplers_.**

- Full-text SHA-256:
  `AB3E8B35AB465876692653C59C07319FACF8AFB073AC9ECEEF3964DA481C5C4C`.
- Inspected: mismatch definition; Assumptions 1--4; Theorems 1--2; proof
  decomposition and bias interpretation.
- Error measure: posterior/score estimation and mismatch under target forward
  marginals; accumulated Fisher-type mismatch.
- Conclusion: KL upper bound decomposing oracle, asymptotic bias, and vanishing
  terms; explicit-dimensional early-stopped specialization.
- Difference: generic target/training mismatch, not the base `L2` exponential-
  tilt conditioning operator.  It is a close sampling-consequence ancestor.
- Field verification: title/authors/venue/year agree between official ICLR
  proceedings abstract page, BibTeX link, and official conference PDF.

## S5 — Approximate reward/event adaptation

**Zhu, Ye, Liu, Wang, Chen (arXiv 2026), _Training-Free Adaptation of Diffusion
Models via Doob's h-Transform_.**

- arXiv 2602.16198; full-text SHA-256:
  `7B41EE3BD0281FBA571AFFCFAB4A946F3CE468402440FE6FC344D855EDEFFCF8`.
- Inspected: Algorithms 1--2; Assumption 5.1; Lemma 5.2; Assumption 5.3;
  Theorem 5.4 and proof architecture.
- Error measure: Monte-Carlo approximation of the dynamic `h` correction
  under the adapted process plus a discretization premise.
- Conclusion: high-probability end-to-end TV bound for event-conditioned
  adaptation.
- Difference: different access (rollouts/event), target, approximation object,
  and assumptions; no collision with the frozen linear identity.
- Field verification: title/authors/arXiv ID/year agree across arXiv full text,
  author publication page, and DBLP CoRR record.

