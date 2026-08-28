# Round 2 Source Ledger

**Verification method.**  Each row used a primary publisher/proceedings,
OpenReview or arXiv record.  Metadata fields checked were title, ordered authors,
year, venue/status and identifier; volume/pages were checked where the primary
record supplied them.  `P` = published/accepted archival, `W` = non-archival
workshop, `A` = arXiv preprint.  Reading locations identify what supported the
mapping decision; they are not claims of full-paper proof audit.

## F01 — long context

| Key | Primary record and status | Inspected location | Role |
|---|---|---|---|
| `golowich25a` | Golowich et al., *The Role of Sparsity for Length Generalization in LLMs*, ICML 2025, PMLR 267:19809--19840 (`P`) | definitions, main theorems, synthetic/natural experiments, limitations | sparsity mechanism |
| `vasylenko2026longcontext` | Vasylenko et al., *Long-Context Generalization with Sparse Attention*, ICLR 2026 (`P`) | §§3--5, conclusion | sparse-attention extrapolation |
| `buitrago25a` | Buitrago & Gu, *Understanding and Improving Length Generalization in Recurrent Models*, ICML 2025, PMLR 267:5856--5874 (`P`) | abstract/result and scope | state-coverage mechanism |
| `chen25ar` | Chen, Ma & Li, *Non-Asymptotic Length Generalization*, ICML 2025, PMLR 267:8621--8682 (`P`) | main result and CFG obstruction | formal boundary |
| `hu25v` | Hu et al., *Efficient Length-Generalizable Attention via Causal Retrieval*, ICML 2025, PMLR 267:24727--24743 (`P`) | algorithm/results | retrieval mechanism |

## F02 — MoE

| Key | Primary record and status | Inspected location | Role |
|---|---|---|---|
| `fedus2022switch` | Fedus, Zoph & Shazeer, *Switch Transformers*, JMLR 23(120):1--39 (`P`) | routing and balance objective | foundation |
| `qiu2025demons` | Qiu et al., *Demons in the Detail*, ACL 2025:5005--5018 (`P`) | balance-loss definition, batch-scope experiments, limitations | scope effect |
| `guo2025advancing` | Guo et al., *Advancing Expert Specialization for Better MoE*, NeurIPS 2025 Oral (`P`) | objectives, gradient analysis, experiments | specialization method |
| `wang2026myth` | Wang, Hayou & Nalisnick, *The Myth of Expert Specialization in MoEs*, arXiv:2604.09780 (`A`) | propositions, five-model results, conclusion | geometry alternative |
| `engmann2026observation` | Engmann, Adriano & Giese, *From Observation to Intervention*, arXiv:2606.10703; ICML PhilML workshop (`W`) | abstract, audit design, 60 metric-layer tests, scope | closest negative result |
| `yoon2026misrouted` | Yoon et al., *When Are Experts Misrouted?*, arXiv:2605.07260 (`A`) | §§3--5, counterfactual blind spot, model/compute appendix | adjacent causal object |
| `ternovtsii2026geometric` | Ternovtsii & Bilak, *Geometric Routing Enables Causal Expert Control*, arXiv:2604.14434 (`A`) | intervention claims and architecture scope | active negative search |

## F03 — continual learning and unlearning

| Key | Primary record and status | Inspected location | Role |
|---|---|---|---|
| `doan2021ntk` | Doan et al., *A Theoretical Analysis of Catastrophic Forgetting through the NTK Overlap Matrix*, AISTATS 2021, PMLR 130:1072--1080 (`P`) | Thm. 1, Cor. 1, §5 | interference mechanism |
| `li2025catastrophic` | Li, Wang & Liu, *Towards Understanding Catastrophic Forgetting in Two-layer CNNs*, ICML 2025, PMLR 267:36057--36095 (`P`) | Thm. 5.2, Cor. 5.3 | feature-learning alternative |
| `gupta2024editing` | Gupta, Rao & Anumanchipalli, *Model Editing at Scale Leads to Gradual and Catastrophic Forgetting*, Findings ACL 2024:15202--15232 (`P`) | §§3.3--3.4, Figs. 2--3 | editing phenomenon |
| `block2025unlearning` | Block, Mokhtari & Shakkottai, *Machine Unlearning under Overparameterization*, NeurIPS 2025 (`P`) | Def. 2.1, Thm. 2.1, §§3--4 | gradient limitation |
| `chourasia2023forget` | Chourasia & Shah, *Forget Unlearning*, ICML 2023, PMLR 202:6028--6073 (`P`) | deletion definition/critique | guarantee neighbor |
| `yu2025impossibility` | Yu et al., *On the Impossibility of Retrain Equivalence in Machine Unlearning*, arXiv:2510.16629 (`A`) | RE/locality definitions, path argument, LLM results | closest theorem |

## F04 — privacy

| Key | Primary record and status | Inspected location | Role |
|---|---|---|---|
| `panda2025privacy` | Panda et al., *Privacy Auditing of Large Language Models*, ICLR 2025 (`P`) | §2.1, §3.1, DP audit equation, Tables 1--3 | canary audit |
| `sander2025verbatim` | Sander et al., *Rethinking the Role of Verbatim Memorization in LLM Privacy*, NeurIPS 2025 (`P`) | §§3.2--5.1, Figs. 2--6 | proxy separation |
| `mangaokar2025member` | Mangaokar et al., *What Really is a Member?*, NeurIPS 2025 (`P`) | Defs. 3.1--3.4, Thm. 5.1, §7 | poisoning impossibility |
| `zhang2025cannot` | Zhang et al., *Membership Inference Attacks Cannot Prove...*, IEEE SaTML 2025:333--345 (`P`) | FPR equations, null-estimation failures, alternatives | native-null failure |
| `nasr2025scalable` | Nasr et al., *Scalable Extraction of Training Data from Aligned, Production Language Models*, ICLR 2025 (`P`) | extraction definition, attack, limits | alignment non-removal |

## F05 — PEFT

| Key | Primary record and status | Inspected location | Role |
|---|---|---|---|
| `zeng2024expressive` | Zeng & Lee, *The Expressive Power of Low-Rank Adaptation*, ICLR 2024 (`P`) | theorem summary/assumptions | expressivity |
| `dayi25a` | Dayi & Chen, *Low-rank fine-tuning lies between lazy training and feature learning*, COLT 2025, PMLR 291:1415--1471 (`P`) | model/convergence/scope | dynamics |
| `li25bm` | Li et al., *Beyond Zero Initialization*, ICML 2025, PMLR 267:35519--35535 (`P`) | theory/experiments | initialization |
| `khaki25a` | Khaki et al., *SparseLoRA*, ICML 2025, PMLR 267:29768--29783 (`P`) | estimator, compute/speed results | sparsity system |
| `zhou25ak` | Zhou et al., *LowRA*, ICML 2025, PMLR 267:79570--79594 (`P`) | quantization method/results | bit allocation neighbor |

## F06 — algorithmic reasoning

| Key | Primary record and status | Inspected location | Role |
|---|---|---|---|
| `velickovic2022clrs` | Veličković et al., *The CLRS Algorithmic Reasoning Benchmark*, ICML 2022, PMLR 162:22084--22102 (`P`) | benchmark/size split | foundation |
| `bevilacqua2023causal` | Bevilacqua et al., *Neural Algorithmic Reasoning with Causal Regularisation*, ICML 2023, PMLR 202:2272--2288 (`P`) | method/results | causal explanation |
| `mirjanic2024latent` | Mirjanić et al., *Latent Space Representations of Neural Algorithmic Reasoners*, LoG 2024, PMLR 231 (`P`) | latent analyses | representation neighbor |
| `rodionov2025discrete` | Rodionov & Prokhorenkova, *Discrete Neural Algorithmic Reasoning*, ICML 2025, PMLR 267:51851--51865 (`P`) | model and extrapolation | discrete alternative |
| `aggarwal2025rethinking` | Aggarwal et al., *Rethinking Test Generalisation in Neural Algorithmic Reasoning*, LoG 2025 Extended Abstracts (`W`) | test-generalization audit | collision |

## F07 — mechanistic representations

| Key | Primary record and status | Inspected location | Role |
|---|---|---|---|
| `makelov2025principled` | Makelov, Lange & Nanda, *Towards Principled Evaluations of Sparse Autoencoders*, ICLR 2025 (`P`) | evaluation failures | proxy critique |
| `karvonen2025saebench` | Karvonen et al., *SAEBench*, ICML 2025, PMLR 267:29223--29264 (`P`) | benchmark/metrics | evaluation collision |
| `nelson2026identifiable` | Nelson, Karaletsos & Locatello, *Toward Identifiable Sparse Autoencoders*, ICML 2026 (`P`) | identifiability object/results | closest theory |
| `arora2026circuits` | Arora et al., *Language Model Circuits Are Sparse in the Neuron Basis*, ICML 2026 Spotlight (`P`) | circuit sparsity comparison | basis counterevidence |

## F08 — test-time adaptation

| Key | Primary record and status | Inspected location | Role |
|---|---|---|---|
| `sun2020ttt` | Sun et al., *Test-Time Training with Self-Supervision*, ICML 2020 (`P`) | setup/results | foundation |
| `zhao2023pitfalls` | Zhao et al., *On Pitfalls of Test-Time Adaptation*, ICML 2023 (`P`) | failure conditions | negative foundation |
| `lee2025parameter` | Lee, *Parameter Dynamics of Online ML and TTA*, NeurIPS 2025 (`P`) | parameter-dynamics object | closest proposed proxy |
| `schirmer2025monitoring` | Schirmer et al., *Monitoring Risks in Test-Time Adaptation*, NeurIPS 2025 (`P`) | risk monitor/results | competing explanation |
| `sheng2025illusion` | Sheng et al., *Illusion of Progress?*, NeurIPS 2025 Datasets & Benchmarks (`P`) | VLM evaluation audit | phenomenon stability |

## F09 — discrete generation

| Key | Primary record and status | Inspected location | Role |
|---|---|---|---|
| `kim2025ordering` | Kim et al., *Train for the Worst, Plan for the Best*, ICML 2025, PMLR 267:30749--30768 (`P`) | ordering theory/Sudoku results | adaptive order |
| `benhamu2025entropy` | Ben-Hamu et al., *Accelerated Sampling... via Entropy Bounded Unmasking*, NeurIPS 2025 (`P`) | algorithm/bound | entropy route |
| `azangulov2026parallel` | Azangulov et al., *Parallel Sampling... via Conditional Independence Testing*, ICLR 2026 (`P`) | CI test/parallel sampler | direct neighbor |
| `ringel2026dependency` | Ringel et al., *Dependency-Guided Parallel Decoding*, arXiv:2604.02560 (`A`) | Thm. 4.2 and exact-dependency cost | direct neighbor |
| `anari2026autospeculation` | Anari et al., *Parallel Sampling via Autospeculation*, STOC 2026:1168--1179 (`P`) | conditional-marginal oracle/query result | complexity collision |
| `bansal2026randomwalks` | Bansal et al., *Understanding Parallel Samplers... via Random Walks*, arXiv:2606.22976 (`A`) | exact random-walk sandbox/results | decisive-object collision |
| `guo2026selfspeculative` | Guo & Ermon, *Self-Speculative Decoding...*, ICLR 2026 (`P`) | exact joint decoding alternative | adjacent collision |

## F10 — data/curriculum/tokenization

| Key | Primary record and status | Inspected location | Role |
|---|---|---|---|
| `ye2025mixing` | Ye et al., *Data Mixing Laws*, ICLR 2025 (`P`) | scaling law/critical proportion | static mixture neighbor |
| `shukor2025mixtures` | Shukor et al., *Scaling Laws for Optimal Data Mixtures*, NeurIPS 2025 (`P`) | mixture law | collision family |
| `luo2026curriculum` | Luo et al., *How Learning Rate Decay Wastes Your Best Data*, ICLR 2026 Oral (`P`) | §§2--4, Thm. 4.1, proof appendix, limitations | anchor phenomenon/result |
| `elgaar2026curriculum` | Elgaar & Amiri, *Curriculum Learning for LLM Pretraining*, arXiv:2601.21698 (`A`) | dynamics/limitations | empirical neighbor |
| `weinshall2020curriculum` | Weinshall & Amir, *Theory of Curriculum Learning, with Convex Loss Functions*, JMLR 21 (`P`) | definitions/main rates | classical collision |
| `lok2025error` | Lok, Sonthalia & Rebrova, *Error dynamics... random reshuffling*, ALT 2025, PMLR 272:736--770 (`P`) | noncommutative polynomial/result | closest math neighbor |
| `liu2026reshuffling` | Liu, *Random Reshuffling Dominates SGD*, COLT 2026, PMLR 336:4859--4882 (`P`) | main dominance theorem/scope | framework neighbor |
| `gastaldi2025tokenization` | Gastaldi et al., *Foundations of Tokenization*, ICLR 2025 (`P`) | consistency conditions | closes generic tokenization |
| `phan2025byte` | Phan et al., *Exact Byte-Level Probabilities from Tokenized LMs*, ICLR 2025 (`P`) | exact correction | closes byte-level variant |

## Metadata discrepancies and confidence

- No author-order, year, page or identifier conflicts were found between the
  publisher/OpenReview/arXiv records used here and the entries added to
  `literature/references.bib`.
- Venue status was the main ambiguity: workshop, submission and arXiv records
  were deliberately not promoted to archival publications.
- Coverage is strongest for admitted-gap closest work and sufficient for the
  seven rejection gates; it is not an exhaustive bibliography of every front.
