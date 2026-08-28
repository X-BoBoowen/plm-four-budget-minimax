# Phase 1R3 Source Ledger

**Evidence cut-off:** `2026-08-09`  
**Protocol:** frozen SHA-256
`10B3678055AB1B7092C168113174CD4012A3ABDACD6EF625EF442AB8EFB921ED`

This ledger records the primary sources that carry Round 3 decisions.  Venue,
year, author order and identifier were checked against the publisher or
proceedings record and, where available, the arXiv/OpenReview record.  Abstracts
and metadata routed search but did not independently admit or close a record.
No statement below relies on a search non-result.

Evidence labels are `VERIFIED RESULT`, `SOURCE-STATED`, `METADATA ONLY`, and
`OUR INFERENCE`.  Loci identify the inspected theorem/definition rather than a
long quotation.

## F01 — Retrieval-augmented learning

| Key | Verified identity and status | Decisive full-text locus | Round 3 use |
|---|---|---|---|
| `basu2024framework` | Basu, Rawat, Zaheer, *A Statistical Framework for Data-dependent Retrieval-Augmented Models*, ICML 2024, PMLR 235 | Section 2, eqs. 6--12; Theorems 3.3--3.4, pp. 6--7 | `VERIFIED RESULT`: excess-risk analysis for jointly learned retriever/predictor classes |
| `guo2025ragnoise` | Guo, Tao, Ming, Nowak, Liang, *Retrieval-Augmented Generation as Noisy In-Context Learning: A Unified Theory and Risk Bounds*, arXiv:2506.03100, preprint | Assumptions 1--5, pp. 2--4; Theorem 1; Proposition 2; Theorems 2--3 | `VERIFIED RESULT`: exact bias--variance and optimal-count regimes for a fixed linear predictor with stipulated retrieval noise |
| `basu2023retrieval` | Basu, Rawat, Zaheer, *A Statistical Perspective on Retrieval-Based Models*, ICML 2023, PMLR 202 | Sections 2.2--2.3; Theorem 3.7, pp. 4--5 | direct statistical neighbor |
| `bangachev2026dimension` | Bangachev, Bresler, Kogan, Polyanskiy, *Is Dimensionality a Barrier for Retrieval Models?*, arXiv:2605.23556, preprint | retrieval-margin definition; Theorems 1.4--1.5; Section 3 | current dimensional upper/lower neighbor |

## F02 — Model merging and task arithmetic

| Key | Verified identity and status | Decisive full-text locus | Round 3 use |
|---|---|---|---|
| `tao2025taskarithmetic` | Tao, Mason, Kulkarni, Boix, *Task Arithmetic Through the Lens of One-Shot Federated Learning*, TMLR 2025 | Section 3, eqs. 3--4; Definition 4.1; Assumptions 4.2--4.5; Theorem 4.6 | `VERIFIED RESULT`: task arithmetic/one-shot-FedAvg identity and matching-order optimization terms |
| `lu2026merginggeometry` | Lu, Bhaskar, Axelrod, Tolstaya, Emrich, *Model Merging on Loss Landscape: A Geometry Perspective*, arXiv:2605.26693, preprint | Assumptions 1--3; Proposition 1; Theorems 1--3; Appendix B.4 | local curvature/subspace characterization and direct collision |
| `sharma2024nonlocalmerge` | Sharma, Roy, Dziugaite, *The Non-Local Model Merging Problem: Permutation Symmetries and Variance Collapse*, arXiv:2410.12766, preprint | Sections 3.1 and 5.1--5.2 | verified non-local/permutation phenomenon; not a theorem closure |
| `ainsworth2023gitrebasin` | Ainsworth, Hayase, Srinivasa, *Git Re-Basin*, ICLR 2023 | Section 4 counterexample; Sections 5.1--5.3 | backward structural neighbor |

## F03 — Weak-to-strong learning and teacher--student mismatch

| Key | Verified identity and status | Decisive full-text locus | Round 3 use |
|---|---|---|---|
| `lang2024w2s` | Lang, Sontag, Vijayaraghavan, *Theoretical Analysis of Weak-to-Strong Generalization*, NeurIPS 2024, DOI 10.52202/079017-1486 | expansion definitions; Theorems 4.1--4.3, pp. 5--7; Section 5 finite-data check | robust-expansion sufficient conditions |
| `medvedev2025w2s` | Medvedev, Lyu, Yu, Arora, Li, Srebro, *Weak-to-Strong Generalization Even in Random Feature Networks, Provably*, ICML 2025, PMLR 267 | Condition 2.1; Models 2.2--2.3; Theorems 3.1--3.3; Section 4 limitation | positive constructions and broad within-model negative boundary |
| `geng2026inevitable` | Geng, Hansen, Li, *Weak-to-Strong Generalization is Nearly Inevitable (in Linear Models)*, arXiv:2605.05742, preprint | Definition 1.1; Theorem 1.1; Theorem A.8 | current result challenging capacity-mismatch explanations |
| `burns2024w2s` | Burns et al., *Weak-to-Strong Generalization: Eliciting Strong Capabilities With Weak Supervision*, ICML 2024, PMLR 235 | empirical protocol and results | phenomenon anchor only |

## F04 — Performative prediction and endogenous data

| Key | Verified identity and status | Decisive full-text locus | Round 3 use |
|---|---|---|---|
| `perdomo2020performative` | Perdomo, Zrnic, Mendler-Du\"nner, Hardt, *Performative Prediction*, ICML 2020, PMLR 119 | Definition of distribution map; Theorem 3.5; Proposition 3.6; Theorem 4.3; Corollary 5.1 | foundation and contraction boundary |
| `khorsandi2025tightperformative` | Khorsandi, Gupta, Mofakhami, Lacoste-Julien, Gidel, *Tight Lower Bounds and Improved Convergence in Performative Prediction*, NeurIPS 2025; arXiv:2412.03671 | Theorems 1, 3 and 6; Lemma 1, pp. 3--6 | matching lower rates and history-based risk minimizers |
| `cutler2024decisiondependent` | Cutler, D\'iaz, Drusvyatskiy, *Stochastic Approximation with Decision-Dependent Distributions*, JMLR 25(90), 2024 | Theorem 7; local asymptotic minimax Theorem 16 | neighboring stochastic-approximation limit |
| `lee2026partiallyperformative` | Lee, Zrnic, *Partially Performative Prediction*, arXiv:2606.07890, preprint | Section 2 model; Theorems 3.2 and 4.1; Remark 4.3 | current partial-decomposition/path-length neighbor |

## F05 — Federated, distributed and Byzantine learning

| Key | Verified identity and status | Decisive full-text locus | Round 3 use |
|---|---|---|---|
| `yang2025byzantinetension` | Yang, Shi, Li, *On the Tension between Byzantine Robustness and No-Attack Accuracy in Distributed Learning*, ICML 2025, PMLR 267 | Theorems 3.1--3.2 and 3.6; Sections 4--5 | sharp no-attack/robustness tradeoff |
| `allouah2023robustdistributed` | Allouah, Guerraoui, Gupta, Pinot, Rizk, *Robust Distributed Learning: Tight Error Bounds and Breakdown Point under Data Heterogeneity*, NeurIPS 2023 | Theorems 1--2 | matching heterogeneity bounds and breakdown point |
| `murata2024minimaxbyzantine` | Murata, Niwa, Fukami, Tyou, *Simple Minimax Optimal Byzantine Robust Algorithm for Nonconvex Objectives with Uniform Gradient Heterogeneity*, ICLR 2024 | Theorems 1--2; Remark 4 | matching minimax rate in the uniform-heterogeneity model |
| `farhadkhani2026poisoning` | Farhadkhani, Guerraoui, Gupta, Pinot, *On the Relevance of Byzantine Robust Optimization Against Data Poisoning*, JMLR 27(87), 2026 | Theorems 1 and 3; one-dimensional construction pp. 23--24 | direct optimization/poisoning bridge |

## F06 — Active/selective learning and strategic human feedback

| Key | Verified identity and status | Decisive full-text locus | Round 3 use |
|---|---|---|---|
| `yan2024substitution` | Yan, Zhang, *The Human-AI Substitution Game: Active Learning from a Strategic Labeler*, ICLR 2024 | Proposition 1.1; Definitions 2.2--2.4 and 3.1; Proposition 2.7; Theorems 3.4 and 5.3 | minimax recursion, lower bound, approximation and multi-task boundary |
| `amin2021abstention` | Amin, DeSalvo, Rostamizadeh, *Learning with Labeling Induced Abstentions*, NeurIPS 2021 | observation model; Theorem 1; DPL-IWAL limitation | backward abstention neighbor |
| `zhuo2026decisiontree` | Zhuo, Nagarajan, *A Simple Approximation Algorithm for Optimal Decision Tree*, Operations Research Letters 64, 2026, article 107370 | main approximation theorem and hardness context | neighboring combinatorial-search collision |

## F07 — Watermarking, provenance and detection

| Key | Verified identity and status | Decisive full-text locus | Round 3 use |
|---|---|---|---|
| `christ2024undetectable` | Christ, Gunn, Zamir, *Undetectable Watermarks for Language Models*, COLT 2024, PMLR 247 | Definitions 5--9; Theorems 11--12, pp. 5--7 | cryptographic possibility under entropy and secret-key access |
| `golowich2024editwatermark` | Golowich, Moitra, *Edit Distance Robust Watermarks via Indexing Pseudorandom Codes*, NeurIPS 2024, DOI 10.52202/079017-0652 | Definitions 2.4/2.6; Theorems 4.1, 5.1, 5.2 | direct edit-robustness collision |
| `zhang2024watermarkssand` | Zhang et al., *Watermarks in the Sand: Impossibility of Strong Watermarking for Language Models*, ICML 2024, PMLR 235 | Section 4.1 quality/perturbation oracles; Theorem 2/full-version Theorem 6 | oracle-conditioned removal impossibility |
| `fairoze2025publicwatermark` | Fairoze et al., *On the Difficulty of Constructing a Robust and Publicly-Detectable Watermark*, AISTATS 2025, PMLR 258 | formal scheme and informal Theorem 4.1 | public-detectability construction route; practicality is source-stated, not a hardness theorem |
| `codinglimits2025watermark` | Francati et al., *The Coding Limits of Robust Watermarking for Generative Models*, accepted IEEE EuroS\&P 2026; arXiv:2509.10577 | coding abstraction; sharp corruption limit and construction | current coding-theory direct neighbor |

## F08 — Adaptive evaluation, benchmark reuse and contamination

| Key | Verified identity and status | Decisive full-text locus | Round 3 use |
|---|---|---|---|
| `blum2015ladder` | Blum, Hardt, *The Ladder*, ICML 2015, PMLR 37 | Theorem 3.1; Corollary 5.2 | adaptive leaderboard guarantee and direct-release failure |
| `oren2024contamination` | Oren et al., *Proving Test Set Contamination in Black-Box Language Models*, ICLR 2024 | Section 2 hypotheses; Proposition 1; Algorithm 1; Theorem 2 | exchangeability/log-probability test without universal power |
| `cheng2025dyepack` | Cheng, Wang, Moayeri, Feizi, *DyePack*, EMNLP 2025 | Section 3.1; Theorem 3.1; Corollaries 3.2--3.3 | prospective benchmark instrumentation and exact null test |
| `dekoninck2024constat` | Dekoninck, Mu\"ller, Vechev, *ConStat*, NeurIPS 2024 | main performance-based procedure and evaluation | operational neighbor; not distribution-free identification |

## F09 — Tool-using agents and verification

| Key | Verified identity and status | Decisive full-text locus | Round 3 use |
|---|---|---|---|
| `akshay2024reachavoid` | Akshay, Chatterjee, Meggendorfer, Z\u030cikeli\'c, *Certified Policy Verification and Synthesis for MDPs under Distributional Reach-Avoidance Properties*, IJCAI 2024 | Section 3; Proposition 1; Theorems 1--2; Definition 1 | exact-model certificate soundness/completeness |
| `winston2026solveragent` | Winston, Winston, Just, *Solver-Aided Verification of Policy Compliance in Tool-Augmented LLM Agents*, arXiv:2603.20449, preprint | encoded SMT policy and runtime interception | `SOURCE-STATED` current direct neighbor |
| `toolgate2026` | *ToolGate: Contract-Grounded and Verified Tool Execution for LLMs*, arXiv:2601.04688, preprint | supplied Hoare-style contracts | `SOURCE-STATED` current direct neighbor |

## F10 — Multi-agent learning and self-play

| Key | Verified identity and status | Decisive full-text locus | Round 3 use |
|---|---|---|---|
| `cai2025a2l` | Cai, Luo, Wei, Zheng, *From Average-Iterate to Last-Iterate Convergence in Games*, NeurIPS 2025 | Assumption 1; Algorithm 1; Theorems 2--4; Corollary 1 | exact average-to-last conversion for linear-utility games |
| `cai2024forgetful` | Cai et al., *Fast Last-Iterate Convergence of Learning in Games Requires Forgetful Algorithms*, NeurIPS 2024 | Assumptions 1--2; Theorems 1--2 | 2-by-2 slow-convergence family for broad OFTRL class |
| `lotidis2025uncertainty` | Lotidis, Mertikopoulos, Bambos, Blanchet, *Multi-Agent Learning under Uncertainty: Recurrence vs. Concentration*, NeurIPS 2025 | Theorems 1--2 and 4 | noisy-game recurrence/concentration boundary |
| `fiegel2026harderpath` | Fiegel, M\'enard, Kozuno, Valko, Perchet, *The Harder Path: Last Iterate Convergence for Uncoupled Learning in Zero-Sum Games with Bandit Feedback*, arXiv:2604.16087, preprint | minimax bandit lower bound and matching algorithms | current rate-level collision |

## F11 — State-space and sequence-model inductive bias

| Key | Verified identity and status | Decisive full-text locus | Round 3 use |
|---|---|---|---|
| `sarrof2024ssm` | Sarrof, Veitsman, Hahn, *The Expressive Capacity of State Space Models: A Formal Language Perspective*, NeurIPS 2024 | Section 2.1; Theorems 1--6; Section 4 | finite-precision language characterization and verified length-generalization phenomenon |
| `terzic2025pdssm` | Terzi\'c et al., *Structured Sparse Transition Matrices to Enable State Tracking in State-Space Models*, NeurIPS 2025 spotlight | Section 2.2; Propositions 1--3 | matching FSA state-dimension construction/lower bound |
| `walker2025slice` | Walker et al., *Structured Linear CDEs: Maximally Expressive and Parallel-in-Time Sequence Models*, NeurIPS 2025 spotlight | Section 3; Theorems 4.1--4.3 | broad structured-matrix expressivity collision |
| `alsmann2026ssm` | Alsmann, Noori, Lange, *On the Expressiveness of State Space Models via Temporal Logics*, ICLR 2026 | Sections 2--3; Theorems 4 and 10; pp. 16--17 | fixed-precision temporal-logic characterization |

## F12 — Causal and invariant representation learning

| Key | Verified identity and status | Decisive full-text locus | Round 3 use |
|---|---|---|---|
| `yao2025invariancecrl` | Yao et al., *Unifying Causal Representation Learning with the Invariance Principle*, ICLR 2025 | Definitions 2.1--2.2; Assumption 2.1; Definition 3.1; Constraints 3.1--3.2; Theorem 3.1; Propositions 3.2--3.3/E.1 | positive block-identification result plus internal nonidentifiability limits |
| `bing2024invariancecrl` | Bing, Wahl, Ninad, Runge, *Invariance & Causal Representation Learning: Prospects and Limitations*, TMLR 2024 | Definition 1; Theorem 1; pp. 4--5 | invariance-only impossibility |
| `kamath2021irm` | Kamath, Tangella, Sutherland, Srebro, *Does Invariant Risk Minimization Capture Invariance?*, AISTATS 2021, PMLR 130 | main IRM/IRMv1 separation and counterexamples | backward direct neighbor |

## Field-verification notes

- PMLR, ICLR proceedings, NeurIPS proceedings, JMLR and IJCAI pages supplied
  publisher identities; arXiv/OpenReview records supplied a second title/author/
  year check where available.
- Preprints are labeled as preprints even when submitted to a venue.  Workshop
  sources were not used to carry an admission or closure decision.
- `codinglimits2025watermark` is labeled by its arXiv-listed EuroS\&P 2026
  acceptance; the two 2026 tool-agent records remain preprints and are retained
  only as current-collision routes.
- The bibliography is a decision bibliography, not a claim of exhaustive field
  coverage.
