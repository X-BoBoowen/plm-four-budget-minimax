# DIRECT-BOUNTY-B1 Source Ledger

Status: theorem-level resolution evidence only. A search non-hit carries no
novelty or openness credit.

## Accounting

- Mandatory works: 11/11 full texts acquired and read (three official
  statements, eight mandated recent/ancestor papers).
- Alternate versions: Chen et al. arXiv v1 and current v2 were both checked;
  they count as one mandatory work, not two sources.
- Supplemental primary full texts: 3 total: OP01 1/8, OP02 1/8, OP03 1/8.
- Total distinct primary works: 14. The frozen caps (8 per lineage, 24 total)
  were not approached.
- Search date: 2026-08-13 (Asia/Shanghai). Searches were restricted to the
  official citation lineages, exact-formulation synonyms, current arXiv/PMLR
  records, and author/current-version pages.

The SHA-256 values below identify the exact PDFs inspected. Page references
are PDF pages, not extracted-text line numbers.

## B1-OP01 — Joint-DP linear contextual bandits

| ID | Primary full text and checked version | Location / PDF SHA-256 | Decisive definitions or results | Exact relation |
|---|---|---|---|---|
| O1-1 (mandatory) | Achraf Azize and Debabrota Basu, “Open Problem: What is the Complexity of Joint Differential Privacy in Linear Contextual Bandits?”, COLT/PMLR 247 (2024), official PDF | <https://proceedings.mlr.press/v247/azize24a.html>; `CE6285909BAB7BE7587B3C68A417A6B8969D4A09C341019663EF39665BBF889E` | Defs. 1–2 and regret, pp. 1–2; upper/lower and Questions 1–3, pp. 3–5 | Controlling source. Context/reward pair is private; JDP releases all actions except the current user's; adversarial context sets are explicitly requested. |
| O1-2 (mandatory) | Fan Chen, Jiachun Li, Alexander Rakhlin, David Simchi-Levi, arXiv:2502.13115. Checked v1 (2025-02-18), title “Near-Optimal Private Learning in Linear Contextual Bandits”, and current v2 (2025-11-05), title “Beyond Covariance Matrix: The Statistical Complexity of Private Linear Regression” | <https://arxiv.org/abs/2502.13115>; v1 `9960A0388A29318437D79382E474CB4B04FDE6A88C93B7C24B14C97BA35D9B48`; v2 `FA6D1906437B5F63FE66C95A3DB8C1417485FAFEEF67086E909C7EE5DB4AD333` | Stochastic-context model, v2 p. 4; JDP Def. 7, p. 20; Thm. 6.2, p. 23 | Privacy adjacency matches the official source, and the algorithm is polynomial time, but contexts are i.i.d. from a fixed distribution. The `sqrt(T)+1/alpha` claim is not an adversarial-context theorem. |
| O1-3 (mandatory) | Sahasrajit Sarmasarkar, “Shuffle and Joint Differential Privacy for Generalized Linear Contextual Bandits”, arXiv:2602.00417v2 (2026-04-27) | <https://arxiv.org/abs/2602.00417>; `CA9337688C368CF4BC35AA1984ED6C4410E333663B350C0AE00D0355DBE740BE` | Adversarial M2, p. 4; JDP Def. C.4, p. 16; Thm. 6.2 / J.8, pp. 8/28; limitation, p. 10 | Reaches adversarial contexts and matching JDP adjacency, but leaves a `sqrt(T/epsilon)`-type privacy correction versus the source lower term `d/(epsilon+delta)`; the paper itself records the gap. GLM generality does not make the rate source-optimal. |
| O1-4 (mandatory) | Sunrit Chakraborty, Saptarshi Roy, Debabrota Basu, “FLIPHAT: Joint Differential Privacy for High Dimensional Sparse Linear Bandits”, AISTATS/PMLR 258 (2025) | <https://proceedings.mlr.press/v258/roy25b.html>; `6217E38894FF340D2184667A0306E22D1474F9D19A117ABF007D07A0382FBCE2` | Model and Def. 2.1, pp. 3–4; lower Thm. 3.2, p. 4; Assumptions 5.2–5.4 and Thm. 5.6, pp. 7–8 | Exact JDP adjacency, but a sparse high-dimensional stochastic-context submodel with anti-concentration/margin structure. It does not answer the adversarial dense linear source. |
| O1-S1 (supplement) | Jiahao He, Jiheng Zhang, Rachel Q. Zhang, “A Reduction from Linear Contextual Bandits Lower Bounds to Estimation Lower Bounds”, ICML/PMLR 162 (2022) | <https://proceedings.mlr.press/v162/he22e.html>; `9245F8D379639C2B3B79B58E4575912E55A9FC9244CC6C84D203A7A0749179D4` | Sec. 4.3 / Prop. 4.3, pp. 8–9 of proceedings PDF | Supplies the stochastic-context JDP lower bound `Omega(sqrt(dT)+d/(epsilon+delta))`; hence it is also a valid adversarial-context lower bound. It does not supply the missing adversarial upper bound. |

## B1-OP02 — Structure-agnostic partial linear model

| ID | Primary full text and checked version | Location / PDF SHA-256 | Decisive definitions or results | Exact relation |
|---|---|---|---|---|
| O2-1 (mandatory) | Yihong Gu, “Open Problem: Structure-Agnostic Minimax Risk for Partial Linear Model”, COLT/PMLR 291 (2025), official PDF | <https://proceedings.mlr.press/v291/gu25b.html>; `72A96E3352B728F6696F00260082097C441B4CD012327DBAA022E207BCE17E0B` | Statistical experiment and Eq. (8), p. 4; Theorem 1 / Eq. (9), p. 4 | Controlling source. Eq. (8) literally uses squared error, while its displayed `n^{-1/2}` benchmark has the scale normally associated with absolute/root risk. No authoritative correction was found. |
| O2-2 (mandatory) | Yihong Gu, Qishuo Yin, Tianxi Cai, Jianqing Fan, “Optimally taming biases in black-box models for efficient semiparametric estimation”, arXiv:2606.06368v1 (2026-06-04) | <https://arxiv.org/abs/2606.06368>; `AAE23C43852FD85CA2CBCDF218B36844A2FFAB1819F187E16A0DA62F875B99AD` | Thm. 2.1, p. 10; minimax definition / Thm. 3.1, pp. 15–16; Appendix A.1 / Thm. A.1, pp. 19–20 | Exact matching `n^{-1/2}+delta_mu^appr+(delta_mu^stoc)^2` only when propensity/auxiliary nuisance is unrestricted and not consistently estimable. Full two-nuisance Appendix A.1 is explicitly nonmatching and uses absolute error, not official Eq. (8)'s literal squared error. |
| O2-3 (mandatory) | Jikai Jin and Vasilis Syrgkanis, “Sharp Structure-Agnostic Lower Bounds for General Linear Functional Estimation”, arXiv:2512.17341v2 (2026-01-05) | <https://arxiv.org/abs/2512.17341>; `0C7328D1C7D8CB462CB6ED05D3C347C3209244D4BC90D45EC5366FF07FA9197C` | General lower-bound theorems in Secs. 6–7; PLM instantiation Thm. 7.5, pp. 29 and 96–97 | Sharp for its general black-box nuisance-radius formulation and supplies an important PLM lower-bound instantiation. It does not identify the matching four-budget approximation/stochastic formula of official Eq. (9). |
| O2-S1 (supplement) | Sivaraman Balakrishnan, Edward H. Kennedy, Larry Wasserman, “The Fundamental Limits of Structure-Agnostic Functional Estimation”, arXiv:2305.04116 (2023 full text) | <https://arxiv.org/abs/2305.04116>; `57BE5566AE48FA193771C7E0F9DC586617D95D5213BEC94316755CB90559C400` | Main structure-agnostic lower-bound formulation and functional results | Backward ancestor for approximation-error lower bounds. It does not disentangle both local-Rademacher stochastic budgets in the source-exact four-budget experiment. |

## B1-OP03 — Noisy zero-sum matrix games

| ID | Primary full text and checked version | Location / PDF SHA-256 | Decisive definitions or results | Exact relation |
|---|---|---|---|---|
| O3-1 (mandatory) | Arnab Maiti, “Open Problem: Optimal Instance-Dependent Sample Complexity for Finding Nash Equilibrium in Two Player Zero-Sum Matrix Games”, COLT/PMLR 291 (2025), official PDF | <https://proceedings.mlr.press/v291/maiti25b.html>; `C139CF2E5DA13DF4E84E48CA1EA1A493E7B4CF7E972949D844BD0355AB7DE2BF` | Standard epsilon-NE and noisy query model, pp. 1–2; target `Theta(H1 log(1/delta)+H2)`, p. 2 | Controlling source: adaptive noisy entry queries, high-probability standard epsilon-NE, general rectangular games, possibly nonunique equilibria. |
| O3-2 (mandatory) | Jiashuo Jiang and Mengxiao Zhang, “An LP-Based Approach for Bilinear Saddle Point Problem with Instance-dependent Guarantee and Noisy Feedback”, arXiv:2602.12513v1 (2026-02-13) | <https://arxiv.org/abs/2602.12513>; `FE1A975140F065A747C5CD7EBD19C17DEFE1C1B73BF29B50A14C42B60F138284` | Defs. 1–2 and noisy access, p. 7; delta/sigma definitions, pp. 11–12; Thm. 6 / Cor. 1, pp. 22–23; dual result, p. 24 | First general-dimension instance-dependent upper analysis, including nonunique games. Its output guarantee is on `E[bar x],E[bar y]` and suboptimality-gap/Euclidean-close notions; no same-model matching lower bound or `H1,H2` characterization is given. |
| O3-3 (mandatory) | Arnab Maiti, Kevin Jamieson, Lillian J. Ratliff, “Instance-dependent Sample Complexity Bounds for Zero-sum Matrix Games”, AISTATS/PMLR 206 (2023) | <https://proceedings.mlr.press/v206/maiti23a.html>; `5733754255D094D16D898D56960B7303EF9C88B7E1B67E30FC8D8E7ADF06DB8F` | n-by-2 model/results, theorem statements in Secs. 3–5 | Matching-style progress only for n-by-2 games under uniqueness/nondegeneracy conditions; not the general source interface. |
| O3-4 (mandatory) | Arnab Maiti, Ross Boczar, Kevin Jamieson, Lillian J. Ratliff, “Near-Optimal Pure Exploration in Matrix Games”, AISTATS/PMLR 238 (2024) | <https://proceedings.mlr.press/v238/maiti24a.html>; `A2433101DAD36E9054B6BEB8BA33DA77934779B1FC915BF0878FFE9E25ADB124` | Strict-PSNE model and upper/lower guarantees in Secs. 2–4 | Near-optimal only for strict pure equilibria (`k=1`); it cannot resolve mixed or nonunique games. |
| O3-S1 (supplement) | Shinji Ito, Haipeng Luo, Taira Tsuchiya, Yue Wu, “Instance-Dependent Regret Bounds for Learning Two-Player Zero-Sum Games with Bandit Feedback”, arXiv:2502.17625 / COLT 2025 | <https://arxiv.org/abs/2502.17625>; `14C69460AED362D9D69F65A29339ECAF10921032EFFFBB8C7CF39F6218BB012A` | Main regret theorems and NE-convergence corollaries | An online self-play regret result. The target, observations, and confidence accounting differ from fixed-confidence pure exploration; it is not a direct theorem collision. |

## Search/collision disposition

Exact-formulation searches used, among others: “adversarial contexts joint
differential privacy linear contextual bandit”, “structure-agnostic minimax
risk partial linear model approximation stochastic error”, and “noisy
zero-sum matrix game instance-dependent sample complexity approximate Nash
equilibrium”. They recovered the mandatory current papers and the backward
ancestors above, but no additional same-interface resolving theorem. This is
only a collision-screen result; it is not evidence that any residual is open
or novel. The resolution verdicts below rest on explicit theorem-interface
mismatches in the inspected primary full texts.
