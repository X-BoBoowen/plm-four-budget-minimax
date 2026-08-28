# Phase 1R9 Frozen Source Ledger

Status: `FROZEN — PRE-SIGNAL SOURCE EVIDENCE ONLY`

Every lead below has twenty fields. Admission is source support, not novelty, theorem, Object validity, or scientific credit.

## `R9-S01`

1. **Source ID:** `R9-S01`.
2. **Domain:** `R9-D01`.
3. **Citation:** W. Ronny Huang, Steve Chien, Om Thakkar, and Rajiv Mathews, “Detecting Unintended Memorization in Language-Model-Fused ASR,” Interspeech 2022.
4. **Stable URL:** `https://arxiv.org/abs/2204.09606`.
5. **Venue/date:** Interspeech 2022; arXiv v2, 2022-06-28.
6. **Source type/status:** primary conference paper and exact author manuscript.
7. **Discovery batch:** `R9-D01-Q1/Q2`.
8. **Primary full-text identity:** arXiv `2204.09606`, five pages.
9. **Exact loci:** §1, p.1, lines 39–69; §2.1–2.3, pp.2–3, especially lines 79–94 and 107–126; §3.1, p.2, lines 128–157; §4.4, p.4, lines 289–320.
10. **Native problem:** detect memorization of owner-planted random canaries in an LM fused into a deployed ASR system.
11. **Input:** planted/extraneous strings converted to audio queries.
12. **Learner access:** black-box top-1 ASR transcripts; owner controls canary insertion and TTS query creation.
13. **Explicitly unavailable information:** LM parameters, LM scores/perplexities at audit time, output posteriors, and direct LM access.
14. **Target:** per-canary membership decision and aggregate memorization contrast.
15. **Assumptions:** known canary/extraneous generator; controlled insertion frequency; fixed AM; TTS/noise intervention can expose LM influence.
16. **Quantifiers:** empirical finite models/datasets and fixed frequency groups; no universal guarantee.
17. **Conclusion:** transcript-only queries can empirically distinguish memorized planted strings in the fused-ASR setting.
18. **Source-native falsifier:** planted versus extraneous matched groups with precision/recall and WER contrast.
19. **Closest-collision warning:** query modality is audio and the intervention uses TTS/noise, not the frozen text-only generative-model interface.
20. **Disposition:** `ADMITTED SOURCE LEAD — OBJECT EXACTNESS NOT IMPLIED`.

## `R9-S02`

1. **Source ID:** `R9-S02`.
2. **Domain:** `R9-D01`.
3. **Citation:** Ashwinee Panda, Xinyu Tang, Milad Nasr, Christopher A. Choquette-Choo, and Prateek Mittal, “Privacy Auditing of Large Language Models,” ICLR 2025.
4. **Stable URL:** `https://arxiv.org/abs/2503.06808`.
5. **Venue/date:** ICLR 2025; arXiv 2025.
6. **Source type/status:** primary peer-reviewed conference paper and exact arXiv version.
7. **Discovery batch:** `R9-D01-Q1/Q4`.
8. **Primary full-text identity:** arXiv HTML `2503.06808`.
9. **Exact loci:** §3.2, lines 78–91; §4.1, lines 97–107; §4.2, lines 108–134 in the opened arXiv HTML.
10. **Native problem:** empirically lower-bound an LLM training procedure’s differential-privacy guarantee using canary-based membership attacks.
11. **Input:** audit canaries and model queries evaluated by a membership-inference statistic.
12. **Learner access:** black-box model interaction, with methods in the paper using losses/log-probabilities or derived substitutes.
13. **Explicitly unavailable information:** neighboring counterfactual training run and exact worst-case privacy loss.
14. **Target:** an empirical privacy lower bound/confidence region.
15. **Assumptions:** controlled canaries; specified attack statistic; sampling model for false-positive control.
16. **Quantifiers:** finite audit repetitions and confidence statements over audit randomness.
17. **Conclusion:** canary design and attack calibration materially tighten empirical privacy audits of LLMs.
18. **Source-native falsifier:** observed TPR/FPR or privacy-region failure under planted canaries.
19. **Closest-collision warning:** the paper’s informative statistics are not natively guaranteed by a text-response-only API.
20. **Disposition:** `ADMITTED SOURCE LEAD — OBJECT EXACTNESS NOT IMPLIED`.

## `R9-S03`

1. **Source ID:** `R9-S03`.
2. **Domain:** `R9-D02`.
3. **Citation:** Yanqi Zhou et al., “Mixture-of-Experts with Expert Choice Routing,” NeurIPS 2022.
4. **Stable URL:** `https://proceedings.neurips.cc/paper_files/paper/2022/hash/2f00ecd787b432c1d36f3de9800728eb-Abstract-Conference.html`.
5. **Venue/date:** NeurIPS 2022.
6. **Source type/status:** primary peer-reviewed conference paper.
7. **Discovery batch:** `R9-D02-Q1/Q3`.
8. **Primary full-text identity:** official NeurIPS PDF, 12 pages.
9. **Exact loci:** §1, pp.1–2, lines 29–74; §3.1, p.3, lines 103–132; §3.2, pp.3–4, lines 133–186; §3.3, p.4, lines 187–220.
10. **Native problem:** learn sparse token-to-expert routing under per-expert capacity while maintaining task performance.
11. **Input:** token representations, learned affinity scores, expert functions, and task training examples.
12. **Learner access:** training-time router/expert parameters and task loss; only selected expert computations are executed.
13. **Explicitly unavailable information:** counterfactual outputs/losses of every unexecuted expert for every token.
14. **Target:** capacity-feasible token assignment and downstream predictive quality.
15. **Assumptions:** fixed experts per layer, top-k selection, batch-level capacity factor, differentiable task training.
16. **Quantifiers:** empirical model/data scales; exact feasibility constraints per batch, not a universal risk theorem.
17. **Conclusion:** expert-choice top-k guarantees fixed expert load by construction and improves measured training/downstream performance.
18. **Source-native falsifier:** over-capacity/dropped-token ratio, assignment feasibility, perplexity, and downstream task loss.
19. **Closest-collision warning:** the source already gives a concrete capacity-feasible assignment; any descriptor that merely re-derives matching/LP feasibility is standard or collided.
20. **Disposition:** `ADMITTED SOURCE LEAD — OBJECT EXACTNESS NOT IMPLIED`.

## `R9-S04`

1. **Source ID:** `R9-S04`.
2. **Domain:** `R9-D02`.
3. **Citation:** Lizhang Chen et al., “ϕ-Balancing for Mixture-of-Experts Training,” ICML 2026.
4. **Stable URL:** `https://l-z-chen.github.io/img_pdf/MoE_ICML2026.pdf`.
5. **Venue/date:** ICML 2026, PMLR 306.
6. **Source type/status:** primary peer-reviewed conference paper.
7. **Discovery batch:** `R9-D02-Q3/Q4`.
8. **Primary full-text identity:** author-hosted ICML proceedings PDF, 18 pages.
9. **Exact loci:** Introduction pp.1–2, lines 74–104; §2.1–2.2, pp.2–3, lines 142–197; §3.1, pp.3–4, lines 235–310; Appendix B following p.13.
10. **Native problem:** balance learned sparse routing over the population without relying on biased minibatch assignment statistics.
11. **Input:** token stream, router probabilities, expert/task network, and task loss.
12. **Learner access:** training-time router probabilities and EMA state; selected expert computations.
13. **Explicitly unavailable information:** exact population routing distribution and all counterfactual expert task losses per token.
14. **Target:** task training with population-level expert-utilization control.
15. **Assumptions:** differentiable router, strictly convex symmetric differentiable potential, streaming minibatches.
16. **Quantifiers:** optimization identities for the population objective plus empirical finite-model validation.
17. **Conclusion:** convex duality yields an online mirror-descent/EMA implementation targeting population routing balance.
18. **Source-native falsifier:** routing-frequency imbalance, potential value, task validation loss, and mismatch between minibatch and population load.
19. **Closest-collision warning:** population balancing and its convex-dual algorithm are already supplied; a new Object cannot be only a new balance potential or standard min-max derivation.
20. **Disposition:** `ADMITTED SOURCE LEAD — OBJECT EXACTNESS NOT IMPLIED`.

## `R9-S05`

1. **Source ID:** `R9-S05`.
2. **Domain:** `R9-D03`.
3. **Citation:** Petar Veličković et al., “The CLRS Algorithmic Reasoning Benchmark,” ICML 2022.
4. **Stable URL:** `https://proceedings.mlr.press/v162/velickovic22a.html`.
5. **Venue/date:** ICML 2022, PMLR 162:22084–22102.
6. **Source type/status:** primary peer-reviewed conference paper.
7. **Discovery batch:** `R9-D03-Q1`.
8. **Primary full-text identity:** official PMLR PDF, 19 pages.
9. **Exact loci:** §4.3–4.4, pp.8–9, especially lines 628–672; §5, p.9, lines 696–710; Appendix A, pp.13–14.
10. **Native problem:** supervised learning to execute fixed classical algorithms and generalize to larger input sizes.
11. **Input:** typed algorithm inputs, outputs, and optional intermediate trajectory hints.
12. **Learner access:** finite training trajectories; validation at size 16; no test labels at inference.
13. **Explicitly unavailable information:** test outputs/hints and any oracle execution at test time.
14. **Target:** typed final outputs (and training hint predictions) with micro-F1 under size shift.
15. **Assumptions:** one of 30 fixed algorithm specifications and its typed input/hint/output schema; generated train/test distributions.
16. **Quantifiers:** empirical finite train/validation/test samples; train/validation size 16 and test size 64 in the principal protocol.
17. **Conclusion:** benchmark baselines often lose substantial performance on graphs four times larger; CLRS provides a common supervised interface.
18. **Source-native falsifier:** typed output error/micro-F1 at each test size, with optional hint error.
19. **Closest-collision warning:** CLRS is a benchmark, not a theorem; later work shows single-size evaluation can misstate asymptotic size behaviour.
20. **Disposition:** `ADMITTED SOURCE LEAD — OBJECT EXACTNESS NOT IMPLIED`.

## `R9-S06`

1. **Source ID:** `R9-S06`.
2. **Domain:** `R9-D03`.
3. **Citation:** Solveig Wittig et al., “Which Algorithms Can Graph Neural Networks Learn?” arXiv:2602.13106, 2026.
4. **Stable URL:** `https://arxiv.org/abs/2602.13106`.
5. **Venue/date:** arXiv v1, 2026-02-13.
6. **Source type/status:** current primary preprint; not treated as peer-reviewed novelty clearance.
7. **Discovery batch:** `R9-D03-Q3/Q4`.
8. **Primary full-text identity:** arXiv PDF, 96 pages.
9. **Exact loci:** Abstract p.1, lines 14–19; §3.2.1–§3.2.2, pp.16–18, lines 913–1061; Theorem 4/Theorem 84, pp.15 and 76, lines 915–919 and 6451–6466; Bellman–Ford refinement, pp.36–38.
10. **Native problem:** characterize when a fixed MPNN class can learn an algorithm from finitely many small instances and extrapolate to arbitrary sizes.
11. **Input:** labeled small graph instances under a specified graph-algorithm target and regularized empirical objective.
12. **Learner access:** supervised small-instance training set and declared MPNN architecture/regularizer.
13. **Explicitly unavailable information:** arbitrary-size test labels and test-time algorithm oracle.
14. **Target:** approximation of the algorithm on arbitrary-size inputs.
15. **Assumptions:** finite Lipschitz hypothesis/algorithm class under a constructed pseudometric; aggregation-specific architecture and regularization conditions.
16. **Quantifiers:** uniform approximation over the stated graph family after a finite training set; task- and architecture-dependent conditions.
17. **Conclusion:** provides sufficient finite-learnability conditions, concrete positive classes, impossibility results, and a Bellman–Ford refinement.
18. **Source-native falsifier:** graph pair indistinguishable to the architecture but separated by the target, or violation of finite-Lipschitz/cover conditions.
19. **Closest-collision warning:** any descriptor seeking a generic necessity/sufficiency characterization of size extrapolation for MPNNs must field-map against this 2026 framework.
20. **Disposition:** `ADMITTED SOURCE LEAD — OBJECT EXACTNESS NOT IMPLIED`.

## `R9-S07`

1. **Source ID:** `R9-S07`.
2. **Domain:** `R9-D04`.
3. **Citation:** Wen Wen et al., “Information-Theoretic Generalization Bounds of Replay-based Continual Learning,” arXiv:2507.12043, v2 2026.
4. **Stable URL:** `https://arxiv.org/abs/2507.12043`.
5. **Venue/date:** current IEEE-format manuscript; arXiv v2, 2026-01-06.
6. **Source type/status:** primary current preprint/manuscript; no novelty clearance inferred.
7. **Discovery batch:** `R9-D04-Q4`.
8. **Primary full-text identity:** arXiv PDF, 24 pages.
9. **Exact loci:** Introduction pp.1–2, lines 17–103; §III.B, pp.3–4, lines 124–242; Theorem IV.1, p.4, lines 345–380.
10. **Native problem:** bound generalization of replay-based continual learning under finite memory across sequential tasks.
11. **Input:** a sequence of labeled task datasets, a selected exemplar subset from each previous task, current-task data, and a loss.
12. **Learner access:** current task dataset and stored replay exemplars; the analysis observes the output hypothesis/random variables.
13. **Explicitly unavailable information:** full old datasets after compression and population risks at training time.
14. **Target:** aggregate population risk/generalization error over tasks.
15. **Assumptions:** task-indexed i.i.d. samples, bounded/sub-Gaussian loss variants, finite selected exemplars, information quantities.
16. **Quantifiers:** for task index `t`, prior tasks `i<t`, data/memory sizes `n, n~`, and randomized learner output; expectation/high-probability variants by theorem.
17. **Conclusion:** decomposes error into current-task, previous-task, and memory-compression terms with information-theoretic bounds.
18. **Source-native falsifier:** empirical versus population risk discrepancy and the exact memory-compression gap in equation (4).
19. **Closest-collision warning:** task boundaries and task-level batches are explicit; the frozen D04 stratum is task-free, one-pass, and prediction-ordered, so equivalence is unresolved rather than assumed.
20. **Disposition:** `ADMITTED SOURCE LEAD — OBJECT EXACTNESS NOT IMPLIED`.

## `R9-S08`

1. **Source ID:** `R9-S08`.
2. **Domain:** `R9-D04`.
3. **Citation:** Lior Friedman and Ron Meir, “Data-dependent and Oracle Bounds on Forgetting in Continual Learning,” CLLA 2026.
4. **Stable URL:** `https://proceedings.mlr.press/v330/friedman26a.html`.
5. **Venue/date:** 4th Conference on Lifelong Learning Agents, PMLR 330:713–735, 2026.
6. **Source type/status:** primary peer-reviewed conference paper.
7. **Discovery batch:** `R9-D04-Q2/Q4`.
8. **Primary full-text identity:** official PMLR record and linked proceedings PDF.
9. **Exact loci:** official record abstract and bibliographic statement, lines 8–23; paper title/abstract specify exemplar-free scope and oracle/data-dependent bounds.
10. **Native problem:** quantify forgetting between sequential tasks for exemplar-free continual learners.
11. **Input:** sequential task data and the learned hypotheses required by the bound/algorithm.
12. **Learner access:** task data and model outputs; no replay exemplars in the main stated setting.
13. **Explicitly unavailable information:** exact future tasks and true population forgetting.
14. **Target:** data-dependent upper bound on forgetting and oracle bound for Gibbs posteriors.
15. **Assumptions:** exemplar-free method; theorem-specific loss/posterior conditions.
16. **Quantifiers:** bounds intended across model/algorithm choices in the stated exemplar-free setting; Gibbs oracle is a separate branch.
17. **Conclusion:** supplies data-dependent and oracle forgetting bounds plus a derived algorithm.
18. **Source-native falsifier:** measured forgetting exceeding the stated bound under its assumptions.
19. **Closest-collision warning:** exemplar-free and task-indexed access differs from the frozen bounded-replay, task-free stream.
20. **Disposition:** `ADMITTED SOURCE LEAD — OBJECT EXACTNESS NOT IMPLIED`.

## Frozen counts

- `R9-D01`: `2` leads.
- `R9-D02`: `2` leads.
- `R9-D03`: `2` leads.
- `R9-D04`: `2` leads.
- Total: `8/10`.
- Lead replacement rights: `0`.

