# Phase 1R8 Source Ledger

**Status:** `FROZEN AT PASS-1 BARRIER`  
**Access date:** 2026-08-09  
**Credit rule:** a source lead is evidence for native problem synthesis only;
it supplies zero theorem, novelty, Idea, or allocation credit.

## R8-D01 — honest partial-participation federated learning

### R8-D01-S01 — admitted lead 1

- **Bibliographic identity:** Bicheng Ying, Zhe Li, Haibo Yang. “Exact and
  Linear Convergence for Federated Learning under Arbitrary Client
  Participation is Attainable.” NeurIPS 2025.
- **Primary/version/URL:** official NeurIPS 2025 conference PDF,
  https://proceedings.neurips.cc/paper_files/paper/2025/file/395409679270591fd2a70abc694cf5a1-Paper-Conference.pdf .
- **Exact loci:** p.1, Eq. (1) and question (PDF lines 25–45); pp.3–4,
  Assumption 1 (lines 429–462); p.7, Theorem 1 (from line 820); p.9,
  discussion of the general nonconvex residual; p.39/Conclusion, limitation
  that correlated Markov participation is not covered.
- **Source fact — phenomenon/decision pressure:** fixed-probability honest
  participation biases ordinary aggregation, while FOCUS uses a push–pull
  state and stochastic matrices to target the uniform client objective.
- **Native interface:** server observes identities/messages of participating
  clients and maintains server/client algorithmic state; clients keep private
  local data and compute local updates. Output is a parameter vector in
  `R^d`; feedback is roundwise participation and model/update exchange.
- **Unavailable information:** unsampled client gradients/data and future
  participation; the paper’s `p_i` are unknown. Correlated Markov histories
  are outside its stated analysis.
- **Target:** `F(x)=N^{-1} sum_i f_i(x)`; convergence or stationarity of the
  declared global objective.
- **Formal facts:** Assumption 1 uses fixed activation probabilities and
  expected aggregation weights; theorems cover smooth strongly convex,
  PL, and general nonconvex regimes with algorithm-specific rates.
- **Explicit-open wording:** the p.1 “Question” is answered in the paper and
  receives `ZERO CREDIT`.
- **Cheap closest-theorem pointer:** `R8-D01-S03` for temporally correlated
  stationary participation; `R8-D01-S02` for the backward unified analysis.
- **Analyst inference (not source fact):** a nonstationary participation law
  is not certified by this source merely because the paper says “arbitrary.”
- **Disposition:** `SOURCE-SUFFICIENT FOR OBJECT SYNTHESIS — ZERO SCIENTIFIC CREDIT`.

### R8-D01-S02 — backward ancestor, not an admitted lead

- **Identity:** Shiqiang Wang and Mingyue Ji. “A Unified Analysis of
  Federated Learning with Arbitrary Client Participation.” NeurIPS 2022.
- **URL/version:** official 14-page proceedings PDF,
  https://proceedings.neurips.cc/paper_files/paper/2022/file/79ba1b827d3fc58e129d1cbfc8ff69f2-Paper-Conference.pdf .
- **Exact loci:** p.1, Eq. (1) and native privacy/interface (lines 25–45);
  pp.1–2, Table 1 and questions (lines 46–126); propositions/corollaries in
  Section 4.
- **Fact:** a participation-dependent term yields bounds for regularized,
  ergodic, mixing, and independent patterns.
- **Reason not admitted:** it is retained as the mandatory backward theorem
  ancestor. Its source-level problem is occupied by its own unified bound and
  it does not create a second residual object beyond S01/S03.
- **Explicit-open wording:** lines 46–50 and 121–126 receive `ZERO CREDIT`.
- **Disposition:** `CLOSE — DIRECT SAME-OBJECT SOURCE COLLISION` for an
  additional Pass-2 lead; source remains usable in the cheap field map.

### R8-D01-S03 — admitted lead 2

- **Bibliographic identity:** Zhenyu Sun, Ziyang Zhang, Zheng Xu, Gauri Joshi,
  Pranay Sharma, Ermin Wei. “Debiasing Federated Learning with Correlated
  Client Participation.” ICLR 2025.
- **Primary/version/URL:** official ICLR 2025 PDF,
  https://proceedings.iclr.cc/paper_files/paper/2025/file/464917b6103e074e1f9df7a2bf3bf6ba-Paper-Conference.pdf .
- **Exact loci:** pp.1–2, problem and Markov minimum-separation model (lines
  9–53); p.5, Theorem 1 (lines 354–415); pp.6–8, Algorithm 1, Lemma 2 and
  Theorem 3 (lines 532–662); p.8, heterogeneous-`R_i` and speedup limitations
  (lines 682–686 and 734–738).
- **Source fact — phenomenon/decision pressure:** correlated nonuniform
  participation produces an unavoidable stationary-weight bias for vanilla
  FedAvg in the paper’s Markov model; a counting-based inverse-frequency
  correction estimates unknown stationary participation and removes the
  asymptotic bias.
- **Native interface:** clients/server observe realized participation and
  roundwise updates; each client maintains two scalar estimators. The server
  does not receive raw local data.
- **Unavailable information:** true availability probabilities, unsampled
  local data/updates, and future participation; the analysis assumes the
  specified irreducible/aperiodic Markov construction and common separation
  parameter.
- **Target:** the uniform global FL objective and its stationarity measure.
- **Formal facts:** Theorem 1 isolates a stationary-distribution bias; Lemma 2
  controls inverse-frequency estimation; Theorem 3 gives an unbiased
  convergence rate under the declared chain.
- **Explicit-open wording:** p.8 statements about heterogeneous separation
  and speedup are `ZERO CREDIT`.
- **Cheap closest-theorem pointer:** S01 (fixed activation, push–pull) and S02
  (mixing participation bounds).
- **Analyst inference:** unknown, time-varying participation outside a fixed
  stationary law is not settled by the counting theorem.
- **Disposition:** `SOURCE-SUFFICIENT FOR OBJECT SYNTHESIS — ZERO SCIENTIFIC CREDIT`.

## R8-D02 — one-shot condensation for a declared learner

### R8-D02-S01 — admitted lead 1

- **Identity:** anonymous. “Toward Bit-Efficient Dataset Condensation: A
  General Framework.” ICLR 2026 submission.
- **Primary/version/URL:** 19-page anonymous OpenReview PDF as crawled in the
  2026 submission window,
  https://openreview.net/pdf/95ea685a038ebbe55d0ab57a7dfa987285d6b4bd.pdf .
- **Exact loci:** p.5, Algorithm 1 and assumptions (PDF lines 547–589);
  Theorems 4.5–4.6 (lines 590–640); pp.14–16, proof of Theorem 4.5 (from line
  1591).
- **Source fact — phenomenon/decision pressure:** under a fixed memory budget
  `M`, storing more low-bit synthetic examples trades a sample-complexity term
  against input-quantization terms.
- **Native interface:** input is training set `T`, a bilevel condensation
  routine, quantizer `Q_b`, and declared training/validation losses; output is
  a quantized synthetic set; feedback consists of inner training and outer
  validation gradients.
- **Unavailable information:** population distribution `D` and future test
  labels. The theorem states a population risk despite the algorithm receiving
  only finite data.
- **Target:** population loss of a predictor trained on the quantized
  condensed data under a fixed bit budget.
- **Formal facts:** `m(b)=floor(M/(bd))`; the bound combines a Rademacher term
  with `2^{-b}` and `2^{-2b}` terms under Lipschitz/smoothness assumptions.
- **Explicit-open wording:** none relied upon.
- **Cheap closest-theorem pointer:** its own Theorem 4.5 is the direct bound;
  `R8-D02-S03` supplies a distinct declared bilevel training map.
- **Analyst inference:** optimizing the displayed scalar bound over `b` would
  not by itself create a new research object.
- **Disposition:** `SOURCE-SUFFICIENT FOR OBJECT SYNTHESIS — ZERO SCIENTIFIC CREDIT`.

### R8-D02-S02 — rejected full text

- **Fact:** primary ICLR 2025 text concerned privacy evaluation of synthetic
  data rather than the frozen full-versus-condensed downstream learner.
- **Disposition:** `CLOSE — NONNATIVE OR HIDDEN-ACCESS PROBLEM` for R8-D02.

### R8-D02-S03 — admitted lead 2

- **Identity:** Yunzhen Feng, Ramakrishna Vedantam, Julia Kempe.
  “Embarassingly Simple Dataset Distillation.” arXiv:2311.07025v1 (2023).
- **Primary/version/URL:** 23-page arXiv v1 PDF,
  https://arxiv.org/pdf/2311.07025 .
- **Exact loci:** abstract and Section 1; Section 3 bilevel objective and exact
  meta-gradient; method sections on Random Truncated BPTT; empirical section
  documenting intercorrelation and boosted nested subsets.
- **Source fact — phenomenon/decision pressure:** direct bilevel
  distillation has high-variance, long-horizon meta-gradients, and arbitrary
  subsets of a jointly distilled set can perform worse than separately
  distilled smaller sets.
- **Native interface:** finite labeled dataset, declared inner training
  trajectory and outer loss; output synthetic inputs/labels; feedback is the
  differentiated training trajectory or randomized truncation estimator.
- **Unavailable information:** unknown future tasks and arbitrary downstream
  learners; the source evaluates declared architectures/training procedures.
- **Target:** downstream performance after training the declared learner on
  the synthetic set, including performance at declared subset budgets.
- **Formal facts:** the source formulates a bilevel objective and a randomized
  truncated-gradient estimator; the subset phenomenon is empirical.
- **Explicit-open wording:** none used for credit.
- **Cheap closest-theorem pointer:** S01 for a population-risk/bit-budget
  bound. The inaccessible Izzo–Zou full text is not used as theorem evidence.
- **Analyst inference:** the observed subset phenomenon does not establish a
  universal impossibility or a theorem about all downstream learners.
- **Disposition:** `SOURCE-SUFFICIENT FOR OBJECT SYNTHESIS — ZERO SCIENTIFIC CREDIT`.

### D02 access failures

The NeurIPS workshop page for Izzo and Zou states GLM/linear-regression
positive results and logistic/kernel negative results, but the primary PDF was
not accessible. Disposition: `EVIDENCE INSUFFICIENT — NO CREDIT`.

## R8-D03 — budgeted adaptive causal intervention design

### R8-D03-S01 — admitted lead 1

- **Identity:** Zihan Zhou, Muhammad Qasim Elahi, Murat Kocaoglu. “Sample
  Efficient Bayesian Learning of Causal Graphs from Interventions.” NeurIPS
  2024.
- **Primary/version/URL:** official 27-page NeurIPS PDF,
  https://proceedings.neurips.cc/paper_files/paper/2024/file/113e6f1d94af5df4f306fbcb3f82339f-Paper-Conference.pdf .
- **Exact loci:** pp.1–2, finite-intervention motivation and infinite
  observational-oracle assumption (lines 14–69); pp.6–7, Theorem 3 and
  Corollary 4 (lines 415–567); Appendix B, explicit sample expression (lines
  1168–1301).
- **Source fact — phenomenon/decision pressure:** graph recovery must account
  for finite interventional samples per target; posterior orientation error
  depends on the interventional divergence, priors, target size, and sample
  count.
- **Native interface:** an essential graph from observational information,
  selected intervention target sets, and samples from each chosen
  interventional distribution; output is a candidate DAG/posterior decision.
- **Unavailable information:** the true DAG and unqueried interventional
  distributions. The paper assumes an infinite observational oracle.
- **Target:** high-probability recovery of the true DAG or a causal query.
- **Formal facts:** Theorem 3 gives a sufficient per-target sample count for
  posterior mass at least `1-gamma`; the algorithm uses a separating system.
- **Explicit-open wording:** the finite-vs-infinite contrast gives no credit.
- **Cheap closest-theorem pointer:** S05 for adaptivity/intervention counts
  with effectively perfect interventions; S03 for stochastic off-target
  actions.
- **Analyst inference:** the theorem does not jointly optimize target choice,
  adaptivity rounds, and finite samples under a single native budget.
- **Disposition:** `SOURCE-SUFFICIENT FOR OBJECT SYNTHESIS — ZERO SCIENTIFIC CREDIT`.

### R8-D03-S02 — field-map source, not admitted

- **Identity:** Aglietti et al. “Active Learning for Optimal Intervention
  Design in Causal Models.” Nature Machine Intelligence 2023 / arXiv:2209.04744.
- **Exact loci:** problem/algorithm and known-graph limitation in the primary
  article text; conclusion explicitly lists unknown causal structure as future
  work.
- **Reason not admitted:** its target is choosing a continuous intervention to
  reach a desired mean with a known graph, not identifying the graph/query
  under the frozen menu. `ZERO CREDIT` to future-work wording.
- **Disposition:** `CLOSE — NONNATIVE OR HIDDEN-ACCESS PROBLEM` for this stratum.

### R8-D03-S03 — admitted lead 2

- **Identity:** Davin Choo, Kirankumar Shiragur, Caroline Uhler. “Causal
  Discovery under Off-Target Interventions.” AISTATS 2024, PMLR 238:1621–1629.
- **Primary/version/URL:** official PMLR PDF,
  https://proceedings.mlr.press/v238/choo24a/choo24a.pdf .
- **Exact loci:** pp.1–2, intervention/action interface and four assumptions
  (PDF lines 55–109); pp.3–4, Problems 5 and main Theorems 6–8 (lines
  282–377); p.4, required edge-cut probabilities (lines 378–390).
- **Source fact — phenomenon/decision pressure:** attempted interventions can
  stochastically affect unintended variables; verification is equivalent to
  stochastic set cover, while search requires a different worst-case
  benchmark.
- **Native interface:** choose one of `k` actions; action `i` draws an actual
  target subset from `D_i`; observe the realized targets and edge orientation
  effects; output a verified/recovered DAG.
- **Unavailable information:** the true DAG. The paper assumes the action
  distributions/cut probabilities and realized target set are known/observed.
- **Target:** expected intervention cost for verification or graph recovery.
- **Formal facts:** Theorem 6 gives logarithmic approximation and NP-hardness;
  Theorem 7 rules out comparison with instance verification cost for search;
  Theorem 8 gives a polylogarithmic algorithm against a worst-MEC benchmark.
- **Explicit-open wording:** unknown `D_i` or unobserved realized targets are
  discussed as limitations and receive `ZERO CREDIT`.
- **Cheap closest-theorem pointer:** S05 for on-target adaptivity and S01 for
  finite interventional samples.
- **Analyst inference:** removing knowledge of `D_i` and observation of the
  realized target changes the native access and is not settled by these
  theorems.
- **Disposition:** `SOURCE-SUFFICIENT FOR OBJECT SYNTHESIS — ZERO SCIENTIFIC CREDIT`.

### R8-D03-S04 — current field-map source

- **Identity:** Mathieu Chevalley, Patrick Schwab, Arash Mehrjou. “Deriving
  Causal Order from Single-Variable Interventions: Guarantees & Algorithm.”
  ICLR 2025.
- **URL:** https://proceedings.iclr.cc/paper_files/paper/2025/file/7a41a2bc087b6d1981235d1718e53f51-Paper-Conference.pdf .
- **Loci/fact:** pp.1–4 define marginal-distribution comparisons and
  epsilon-interventional faithfulness; Theorem 4 bounds a causal-order score;
  pp.9–10 list nonasymptotic sample/intervention selection as future work.
- **Disposition:** field-map only; future wording `ZERO CREDIT`.

### R8-D03-S05 — backward field-map source

- **Identity:** Davin Choo, Kirankumar Shiragur. “Adaptivity Complexity for
  Causal Graph Discovery.” UAI 2023 / arXiv:2306.05781v1.
- **URL:** https://arxiv.org/pdf/2306.05781 .
- **Loci/fact:** pp.1–2 define `r` adaptive batches and total intervention
  count; the main results give matching interpolation between nonadaptive and
  fully adaptive regimes.
- **Disposition:** field-map ancestor; not an additional Pass-2 lead.

## R8-D04 — calibration-only post-training quantization

### R8-D04-S01 — admitted lead 1

- **Identity:** Jinjie Zhang, Yixuan Zhou, Rayan Saab. “Post-training
  Quantization for Neural Networks with Provable Guarantees.” arXiv:2201.11113v3;
  SIAM Journal on Mathematics of Data Science 2023.
- **Primary/version/URL:** 36-page arXiv v3 PDF,
  https://arxiv.org/pdf/2201.11113 .
- **Exact loci:** pp.2–5, GPFQ input and Algorithm 1 (PDF lines 97–422); p.6,
  Theorem 3.1 (lines 423–504); subsequent corollaries for bounded/Gaussian
  input classes.
- **Source fact — phenomenon/decision pressure:** GPFQ sequentially quantizes
  weights using a calibration/data matrix so that layer preactivations track
  those of the fixed full-precision model; single-layer error decreases with
  overparameterization under random-input assumptions.
- **Native interface:** fixed pretrained weights, input mini-batches, finite
  quantization alphabet; output quantized weight matrices; feedback is
  activation/preactivation discrepancy on those batches.
- **Unavailable information:** future deployment inputs/labels, retraining
  trajectory, test risk, and an oracle bit allocation.
- **Target:** function/preactivation discrepancy and, operationally,
  compression-induced prediction degradation.
- **Formal facts:** Theorem 3.1 controls `||Xw-Xq||_2^2` for independent
  bounded input columns; the stated theory is single-layer, with CNN and
  sparsity extensions under declared assumptions.
- **Explicit-open wording:** none used.
- **Cheap closest-theorem pointer:** its own Theorem 3.1 is the nearest
  calibration-sample guarantee; S02 removes calibration rather than proving a
  calibration-to-deployment statement.
- **Analyst inference:** calibration discrepancy is not automatically a
  deployment-risk certificate for a data-dependent multilayer quantizer.
- **Disposition:** `SOURCE-SUFFICIENT FOR OBJECT SYNTHESIS — ZERO SCIENTIFIC CREDIT`.

### R8-D04-S02 — rejected full text

- **Identity:** Alireza Ghaffari, Sharareh Younesian, Boxing Chen, Vahid
  Partovi Nia, Masoud Asgharian. “Rethinking Post-Training Quantization:
  Introducing a Statistical Pre-Calibration Approach.” arXiv:2501.09107 (2025).
- **Loci/fact:** Sections 2, 4 and 5 replace real calibration activations with
  orthogonal pseudo-activations and a weight-distribution proxy; the source is
  primarily a data-free/pre-calibration method.
- **Reason not admitted:** it does not use the frozen calibration-only
  learner interface and its empirical deployment claims do not supply a
  calibration generalization theorem.
- **Disposition:** `CLOSE — NONNATIVE OR HIDDEN-ACCESS PROBLEM` for R8-D04.

Two additional OpenReview endpoints were inaccessible. They receive
`EVIDENCE INSUFFICIENT — NO CREDIT` and cannot support a Card.
