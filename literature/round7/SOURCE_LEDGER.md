# Round-7 Primary Source Ledger

Metadata fields were cross-checked against primary proceedings/OpenReview/arXiv
records where available.  `Decision use` records only what was actually used.

| Key | Primary source | Venue/year and URL | Full-text status | Decision use |
|---|---|---|---|---|
| S01 | Chidambaram, Gatmiry, Chen, Lee, Lu, *What does guidance do?* | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/9a3942c235daa9c5f62a8598ae81a946-Abstract-Conference.html) | inspected | guidance dynamics, score-error/off-support theorem and simple-setting limit |
| S02 | *Source-Guided Flow Matching* | [arXiv:2508.14807 / ICLR 2026](https://arxiv.org/abs/2508.14807) | inspected | source-modification access and transport target |
| S03 | *Categorical In-Context Learning with Transformers* | ICLR-2026 primary OpenReview/arXiv entry | inspected | attention-only limitation and richer-architecture construction |
| S04 | Tong et al., *MLPs Learn In-Context* | ICLR 2025 primary proceedings | inspected | architecture-aligned ICL neighbor |
| S05 | Frey, Zhu, Gastpar, *Block-Sample MAC-Bayes Generalization Bounds* | [ICLR 2026](https://openreview.net/pdf?id=pelxC06W8U) | inspected | expectation bound and high-probability negative theorem |
| S06 | *Imitation Learning as Return Distribution Matching* | ICLR-2026 primary OpenReview/arXiv entry | inspected | policy-history requirement and exact objective |
| S07 | *Selective Omniprediction and Fair Abstention* | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/file/3826a7e2a07ee41ca42eaf57ed337df4-Paper-Conference.pdf) | inspected | selective prediction neighbor; not used to import access |
| S08 | Huang, Lu, Robinson, Yang, Zhang, Jegelka, Li, *On the Stability of Expressive Positional Encodings for Graphs* | [ICLR 2024](https://openreview.net/pdf/da037814874ad9b5d5e4d54c3a585436f85c792f.pdf) | inspected | stable and universally expressive direct collision |
| S09 | Nissim, Stemmer, Tsfadia, *Does Differential Privacy Make PAC Learning Much Harder?* | [COLT 2026](https://proceedings.mlr.press/v336/nissim26a.html) | inspected | qualitative characterization, quantitative bounds and explicit open problems |
| S10 | Cherapanamjeri, Garg, Rajaraman, Sekhari, Shetty, *The Space Complexity of Learning-Unlearning Algorithms* | [COLT 2025](https://proceedings.mlr.press/v291/cherapanamjeri25b.html) | inspected completely | R7-G01 lower, ticketed upper, reductions and Open Problem 1 |
| S11 | Ghazi, Kamath, Kumar, Manurangsi, Sekhari, Zhang, *Ticketed Learning--Unlearning Schemes* | [COLT 2023](https://proceedings.mlr.press/v195/ghazi23a.html) | inspected | stronger-access ancestor for R7-G01 |
| S12 | Ullah, Mai, Rao, Rossi, Arora, *Machine Unlearning via Algorithmic Stability* | [COLT 2021](https://proceedings.mlr.press/v134/ullah21a.html) | inspected previously and identity rechecked | different approximate/stability lineage |
| S13 | Goel, Hanneke, Moran, Shetty, *Adversarial Resilience in Sequential Prediction via Abstention* | [NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1967f962c7c2083618236d80eeb9d1ac-Abstract-Conference.html) | inspected | known-marginal general-VC and restricted unknown-marginal baseline |
| S14 | Yu, Blanchard, *Distribution-Free Sequential Prediction with Abstentions* | [arXiv:2602.17918 / COLT 2026](https://arxiv.org/abs/2602.17918) | inspected completely | oblivious general-VC, adaptive structured-class results and explicit open cell |
| S15 | Edelman, Goel, *Reliable Abstention under Adversarial Injections: Tight Lower Bounds and New Upper Bounds* | [arXiv:2602.20111](https://arxiv.org/abs/2602.20111) | inspected | VC-1 lower and robust-witness/certificate upper neighbor |
| S16 | *Data Mixing Can Induce Phase Transitions in Learning* | NeurIPS-2025 primary proceedings | inspected | information-allocation phase-transition microcosm |
| S17 | *How Data Mixing Shapes In-Context Learning* | NeurIPS-2025 primary proceedings | inspected | learned-model side of the nonrepresentative comparison |
| S18 | Setlur et al., *Scaling Test-Time Compute Without Verification or Reinforcement Learning* | ICML-2025 primary proceedings | inspected | internal-compute access |
| S19 | *Thinking versus Doing* | NeurIPS-2025 primary proceedings | inspected | environment-interaction access |
| S20 | *Computational Intractability of Strategizing versus Multiplicative Weights* | COLT-2025 primary proceedings | inspected | broad-game hardness |
| S21 | *Strategyproof Learning with Advice* | ALT-2025 primary proceedings | inspected | structured mechanism-design neighbor |
| S22 | *Improved Differentially Private Regret for Online Learning* | ALT-2026 primary proceedings | inspected | remaining logarithmic-factor private-experts gap |
| S23 | nonhomogeneous/NNLS implicit-bias papers | ICML-2025 and AISTATS-2025 primary proceedings | inspected | historical optimizer mechanism exclusion |
| S24 | extensive-width quadratic-network feature-learning paper | JMLR-2026 primary article | inspected | current feature-learning coverage |

## Verification notes

- S10 metadata matches PMLR volume 291, pages 1185--1193; its arXiv full
  version contains the numbered theorems, appendices and Open Problem 1 used.
- S14 metadata matches arXiv:2602.17918 (Jialin Yu, Moïse Blanchard); the
  decision relies on its full conclusion, not the abstract alone.
- S15 metadata matches arXiv:2602.20111 (Ezra Edelman, Surbhi Goel).
- S05 metadata matches the ICLR-2026 OpenReview PDF and the authors Matthias
  Frey, Jingge Zhu and Michael C. Gastpar.
- S08 metadata and authors match the ICLR-2024 OpenReview paper.
- Sources without a stable proceedings URL in this ledger are used only for
  killed-domain context, not as the decisive evidence for either survivor.

No bibliographic verification result is treated as theorem verification; all
decisive scientific fields were read in primary full text.
