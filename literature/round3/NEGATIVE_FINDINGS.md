# Phase 1R3 Negative Findings

These are scientific closures, not a shortage report.  Each disposition rests
on a positive fatal gate or a direct theorem collision.  Search non-results are
reported only as coverage metadata.

| Front | Strongest theorem anchors | Tempting formulation | Earliest fatal gate(s) | Closure reason |
|---|---|---|---|---|
| F01 RAG | Basu 2024 Thms. 3.3--3.4; Guo 2025 Thm. 1/Prop. 2/Thms. 2--3 | infer optimal retrieval count from learned-retriever scores | G3, G4, G7 | learned classification retriever and fixed Gaussian noisy-ICL model have different objects; noise law is not identified; selection adds a second theorem |
| F02 model merging | Tao 2025 Thm. 4.6; Lu 2026 Thms. 1--3 | weight-only geometry predicts merge benefit | G4, G5, G7, G10 | curvature/data are unavailable in weight-only access; Hessian/Fisher access changes the interface; the curvature diagnostic is already occupied |
| F03 weak-to-strong | Lang 2024 Thms. 4.1--4.3; Medvedev 2025 Thms. 3.1--3.3/Section 4; Geng 2026 Thm. 1.1 | one gold-free improvement condition | G3, G4, G7, G10 | expansion, random-feature and logistic-dynamics regimes are not one quantifier set; obvious conditions are latent; submodels already have boundaries |
| F04 performative | Perdomo 2020; Khorsandi 2025; Lee--Zrnic 2026 | dynamic regret under unknown endogenous/exogenous mixture | G4, G7, G10 | comparator/decomposition is unobserved; static/history rate already tight; identification and regret are separate |
| F05 Byzantine | Allouah 2023; Murata 2024; Yang 2025; Farhadkhani 2026 | new heterogeneity/breakdown frontier | G2, G10 | matching rates, sharp breakdown, no-attack Pareto tradeoff and poisoning bridge already occupy the natural same-access cells |
| F06 active/selective | Yan--Zhang 2024; Amin et al. 2021; Zhuo--Nagarajan 2026 | strategic human abstention boundary | G1, G5, G7, G10 | adversarial formal labeler is not a verified human phenomenon; formal game already has recursion/lower/approximation; effective version-space representation adds another bridge |
| F07 watermarking | Christ 2024; Golowich--Moitra 2024; Zhang 2024; coding limits 2025 | public/robust/unforgeable same-access boundary | G3, G4, G7, G10 | secret/public keys, symbolic/semantic edits and quality-oracle attacks differ; coding and crypto axes are densely occupied |
| F08 adaptive evaluation | Ladder; Oren 2024; DyePack 2025; ConStat 2024 | unified adaptive-reuse contamination test | G3, G5, G7 | hidden-holdout release control, log-probability exchangeability and prospective sentinels are different access models; overfitting and exposure are different causal targets |
| F09 tool agents | Akshay et al. 2024 Thms. 1--2; 2026 SMT/contract gates | verify natural-language tool tasks end to end | G3, G4, G7, G10 | supplied-model/specification certificates do not verify semantic adequacy or hidden world state; those are separate breakthroughs |
| F10 self-play | Cai et al. 2024 Thms. 1--2; Cai et al. 2025 Thms. 2--4; Fiegel et al. 2026 | memory-decay characterization | G4, G7, G10 | universal code property is not native/decidable; restricted classes collide; LLM self-play lacks a fixed observable game |
| F11 state-space models | Sarrof 2024 Thms. 1--6; Terzi\'c 2025 Props. 2--3; Walker 2025 Thms. 4.1--4.3; Alsmann 2026 Thms. 4/10 | expressivity condition predicts learnability/length generalization | G3, G7, G10 | representation and optimization are different guarantees; FSA state-dimension and structured-expressivity cells already have matching results |
| F12 causal/invariant | Bing 2024 Thm. 1; Yao 2025 Thm. 3.1/Props. 3.2--3.3 | minimal invariant condition for latent recovery | G3, G4, G6, G10 | positive theorem grants grouping/latent sufficiency; condition is not learner-observable; simulator-ground-truth probe is not native |

## Cross-front pattern

The dominant failure is not lack of mathematical activity.  It is that timely
ML phenomena are surrounded by results using different information models.
Attempting to connect them repeatedly requires one theorem to make a latent
quantity observable and another theorem to obtain the desired learning or
computational guarantee.  This is precisely the double-breakthrough pattern
excluded by G7.

## Closed-formulation audit

- G07's compatible-world selector was not used.  The RAG adaptive-stopping
  temptation was closed rather than converted into another robust selector.
- No MoE routing statistic was used to infer a causal expert effect, so R2-G01
  remains closed.
- No universal minimal-history or deletion quotient was proposed.  Explicit
  self-play update memory is a different object and was itself closed, so
  R2-G02 remains closed.
- No scalar exposure or ordered affine commutator appeared, so R2-G03 remains
  closed.

## Negative evidence boundary

The following are **not** conclusions of Round 3:

- that the twelve fields contain no open problems;
- that no future source pair can define a seam;
- that a blocked or unindexed paper would preserve a candidate;
- that failure of a CPU search proves infeasibility;
- that the five `R3-Sxx` records are theorem seams.

The conclusion is narrower: under the frozen native-interface, single-
breakthrough and collision gates, none of the audited source pairs currently
warrants formulation-level audit.
