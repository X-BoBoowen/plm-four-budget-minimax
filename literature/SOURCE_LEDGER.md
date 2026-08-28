# Source Ledger

Last audit: 2026-08-08. This is the source-level audit trail, not a claim that every source has been read end to end.

## Verification summary

- **70 primary-source identities admitted:** 67 arXiv records were checked directly through the arXiv API; three 2026 records were checked on their OpenReview forums. Ordered authors, exact title, year, identifier and primary URL are in `references.bib`.
- **Identity grade:** all 70 are `Verified` for identity. Formal venue status is asserted below only where an official proceedings/OpenReview page was checked. Otherwise the conservative status is “arXiv record; venue not relied on.”
- **Content grade:** `C` means abstract, introduction/related work, operative theorem or central conclusion, and limitations/discussion were inspected; `P` means primary abstract plus relevant paper passages or official proceedings page were inspected; `I` means identity/abstract-level breadth evidence only. Only `C`/`P` sources support gap-defining claims.
- **Evidence labels:** `VERIFIED RESULT` is tied to a theorem or core result in the paper; `SOURCE-STATED` is an author-stated limitation/open question; `OUR INFERENCE` is a synthesis and is never treated as an absence proof.
- **Metadata warnings:** arXiv submission year can precede the proceedings year; Shumailov et al. changed the public title across versions/publication; an anonymous ICLR 2026 SSL submission has conflicting indexed status and is therefore counter-search context only, not an admitted bibliographic identity.
- **Verification-grade totals:** `Verified` 70 admitted identities; `Check suggested` 1 anonymous/status-conflicted discovery record; `Needs fix` 0 admitted records; `Unverifiable` 0 admitted records. The one check-suggested record is excluded from core evidence and BibTeX.
- **Discrepancy severity:** no critical conflict among admitted identifiers/titles; warnings are preprint-versus-proceedings year/status and version-title drift; informational differences are capitalization and venue formatting.

## Breadth inventory

The exact canonical record for each arXiv ID is in `references.bib`; the table adds frontier, status/depth, and evidentiary role. “Official” means the venue page was checked during this pass.

| Frontier | Primary-source records (arXiv ID; short title) | Status / depth / use |
|---|---|---|
| F01 In-context learning | 2208.01066 Garg, *What Can Transformers Learn In-Context?*; 2211.15661 Akyürek, *What learning algorithm is in-context learning?*; 2212.07677 von Oswald, *Transformers learn in-context by gradient descent*; 2306.04637 Bai, *Transformers as Statisticians*; 2408.01367 Furuya, *Universal In-context Learners*; 2506.05200 Li, *Transformers Meet In-Context Learning*; 2505.12138 Lu, *cross-task prior and regularization* | Akyürek/Bai/Li/Lu `C`; others `I/P`. Expressivity, constructed algorithms, trained meta-learning. |
| F01 latest collision | OpenReview: Shen et al., *Understanding ICL on Structured Manifolds*; Wakayama–Suzuki, *ICL Is Provably Bayesian Inference* | Shen: ICLR 2026 Poster, `P`; Wakayama–Suzuki: submitted to ICLR 2026, not counted as accepted, `P`. |
| F02 Reasoning / test-time compute | 2310.07923 Merrill, *Expressive Power…Chain of Thought*; 2408.03314 Snell, *Scaling LLM Test-Time Compute Optimally*; 2502.05171 Geiping, *Latent Reasoning*; 2507.14417 Gema, *Inverse Scaling*; 2505.20522 Wang, *Scaling over Scaling* | Merrill/Snell/Gema/Wang `C/P`; Geiping `I`. Complexity capacity, compute allocation, plateau and degradation. |
| F03 Self-supervised / contrastive | 1902.09229 Arora, *Theoretical Analysis of Contrastive…*; 2102.08850 Zimmermann, *Contrastive Learning Inverts…*; 2106.04619 von Kügelgen, *Data Augmentations…Content from Style*; 2106.04156 HaoChen, *Spectral Contrastive Loss*; 2212.11491 Gupta, *Projection Head*; 2303.09166 Daunhawer, *Multimodal Contrastive Identifiability* | Zimmermann/Daunhawer `C`; Arora/von Kügelgen/HaoChen `P`; Gupta `I`. Identifiability and downstream guarantees. |
| F04 Width / feature learning | 1806.07572 Jacot, *Neural Tangent Kernel*; 1805.09545 Chizat, *Optimal Transport*; 1812.07956 Chizat, *Lazy Training*; 2002.09277 Woodworth, *Kernel and Rich Regimes*; 2011.14522 Yang–Hu, *Feature Learning in Infinite Width*; 2409.17858 Bordelon, *Feature Learning…Scaling Laws*; 2406.03260 Bassetti, *finite-width Bayesian deep linear networks* | Woodworth/Yang–Hu/Bordelon/Bassetti `C`; foundations `P`. Regime transitions and finite-width effects. |
| F05 Optimization / implicit bias / grokking | 2103.00065 Cohen, *Edge of Stability*; 2207.12678 Li, *Progressive Sharpening*; 2210.04860 Agarwala, *Second-order regression…*; 2201.02177 Power, *Grokking*; 2210.01117 Liu, *Omnigrok*; 2311.18817 Lyu, *Early and Late Phase Implicit Biases*; 2503.02809 Liu, *Minimalist Edge-of-Stability* | Lyu/Liu-2025 `C/P`; remaining `I/P`. Mechanism examples and crowding evidence. |
| F06 Generalization / PAC-Bayes | 1703.11008 Dziugaite–Roy, *Nonvacuous Generalization Bounds*; 1707.09564 Neyshabur, *PAC-Bayesian…Margins*; 1902.04742 Nagarajan–Kolter, *Uniform convergence may be unable…*; 2209.02525 Clerico, *Deterministic PAC-Bayes*; 2402.13285 Viallard, *PAC-Bayes…Gibbs Distributions* | All `I/P`. Broad-framework coverage and negative-selection evidence; no gap shortlisted. |
| F07 Diffusion / flow | 2011.13456 Song, *Score-Based…SDEs*; 2209.11215 Chen, *Sampling is as easy as learning the score*; 2308.03686 Benton, *Nearly d-Linear…*; 2303.08797 Albergo, *Stochastic Interpolants*; 2210.02747 Lipman, *Flow Matching*; 2410.09046 Potaptchik, *Linear Convergence…Manifold Hypothesis* | Chen/Benton/Potaptchik `C`; Song/Albergo/Lipman `P`. Sampling bounds and low-dimensional structure. |
| F07 latest collision | OpenReview: Pi et al., *Learning Manifold Data with Flow Matching* | ICML 2026 regular, `C/P`; near-minimax intrinsic-dimension flow bounds under a linear-subspace model. |
| F08 Conformal / uncertainty under shift | 2106.00170 Gibbs, *Adaptive Conformal Inference*; 2208.08401 Gibbs, *Online Prediction with Arbitrary Shifts*; 2202.13415 Barber, *Beyond Exchangeability*; 2208.02814 Angelopoulos, *Conformal Risk Control*; 2405.06627 Prinster, *Validity…Any Data Distribution* | Gibbs-2022/Prinster `C`; others `P`. Validity, local regret, weighting, and construction complexity. |
| F09 Offline RL | 2107.06226 Uehara, *Pessimistic Model-based Offline RL*; 2106.06926 Xie, *Bellman-consistent Pessimism*; 2111.10919 Foster, *Fundamental Barriers…Function Approximation*; 2403.17091 Jia, *State Aggregation and Trajectory Data*; 2406.11686 Golowich–Moitra, *Inherent Bellman Error* | Jia/Golowich–Moitra `C`; others `P`. Coverage characterizations and approximation-error barriers. |
| F10 Synthetic data / collapse | 2305.17493 Shumailov, *Curse of Recursion*; 2307.01850 Alemohammad, *Self-Consuming…MAD*; 2402.07043 Dohmatob, *Tale of Tails*; 2402.07712 Dohmatob, *Regression*; 2404.01413 Gerstgrasser, *Is Model Collapse Inevitable?* | Dohmatob-tail/Gerstgrasser `C`; others `P`. Recursive replacement, tail loss, mixing/accumulation. |
| F11 Preference learning | 2305.18290 Rafailov, *Direct Preference Optimization*; 2310.12036 Azar, *General Theoretical Paradigm…Preferences*; 2405.19534 Chen, *Algorithms Do Not Learn Preference Rankings*; 2505.06273 Cho, *Policy-labeled Preference Learning*; 2506.22578 Lv, *Hidden Link…RLHF and Contrastive Learning* | Azar/Chen/Cho `C/P`; Rafailov/Lv `P`. Link misspecification, ranking recovery, policy labels. |
| F12 Multiview / multimodal foundations | 1905.06642 Gresele, *Incomplete Rosetta Stone*; 2311.04056 Yao, *Multi-View Causal Representation…Partial Observability*; 2504.10143 Cai, *Value of Cross-Modal Misalignment*; 2601.19597 Cai, *Geometric Mechanics of Contrastive…* | Cai-2025 `C`; Cai-2026 `P`; Gresele/Yao `P`. Partial views, misalignment, geometry. |

## Gap-determining content audits

| Source | Sections actually inspected | Operative evidence and relation | Label / confidence |
|---|---|---|---|
| Akyürek et al. 2211.15661 | Abstract; introduction; Theorems 1–2; related work; discussion | Explicit transformer constructions implement a gradient step and Sherman–Morrison-style update on linear regression; learned models are compared with these procedures. Does not itself characterize robust task-family switching after train/test prior shift. | `VERIFIED RESULT`; high |
| Bai et al. 2306.04637 | Abstract; introduction; algorithm-selection construction; assumptions; main theorems; related work | ReLU-attention transformers can implement several in-context algorithms and select among them using pre-ICL tests or post-ICL validation, with sample-complexity statements. Strong counterevidence to any generic “algorithm selection is unexplained” claim. | `VERIFIED RESULT`; high |
| Li et al. 2506.05200 | Abstract; related work; Theorem 1; construction; discussion | Universal approximation result for ICL under function-class regularity/covering structure is existential; it does not establish which algorithm a trained finite model selects under distribution shift. | `VERIFIED RESULT` + `OUR INFERENCE`; high/medium |
| Lu–Yu 2505.12138 | Abstract; introduction; related work; main setup/results | Meta-training can learn a cross-task prior and regularization in a specified linear-Gaussian regime. It narrows the trained-ICL gap and raises collision risk for G01. | `VERIFIED RESULT`; medium-high |
| Shen et al. 2026 | Official forum; paper abstract/introduction; result summary | Gives prompt/task scaling and intrinsic-dimension rates for Hölder regression on manifolds, linking attention to kernel prediction. Geometry-specific ICL is therefore already active. | `VERIFIED RESULT`; high for stated scope |
| Wakayama–Suzuki 2026 submission | Official forum; PDF abstract/introduction; risk-decomposition summary | Finite-sample Bayes-gap/posterior-variance decomposition for heterogeneous task mixtures and uniform attention. Status is submitted, so used as collision evidence, not settled venue evidence. | `VERIFIED RESULT` within manuscript; medium |
| Merrill–Sabharwal 2310.07923 | Abstract; introduction; main complexity characterization; limitations | Chain-of-thought changes the complexity class of functions expressible with bounded-size transformers. The paper explicitly separates expressivity from learnability/training. | `VERIFIED RESULT` + `SOURCE-STATED`; high |
| Snell et al. 2408.03314 | Abstract; compute-optimal allocation sections; oracle/difficulty setup; limitations | Empirical compute allocation depends on problem difficulty and verifier/proposal behavior; oracle-style difficulty information appears in the idealized allocation. | `VERIFIED RESULT`; medium-high |
| Gema et al. 2507.14417 | Abstract; related work; experimental design; conclusion/limitations; theorem search | Reports empirical inverse scaling under some test-time-compute strategies; no general monotonicity theorem was found. | `VERIFIED RESULT`; medium |
| Wang et al. 2505.20522 | Abstract; scaling-plateau analysis; discussion | Documents plateau behavior as compute is increased. Supports a boundary question but is also strong collision evidence. | `VERIFIED RESULT`; medium |
| Zimmermann et al. 2102.08850 | Abstract; assumptions; main identifiability theorem; limitations | Under injective latent generation, uniform spherical latent variables and matched von Mises–Fisher structure, contrastive learning recovers latents up to a restricted transformation. | `VERIFIED RESULT`; high |
| Daunhawer et al. 2303.09166 | Abstract; Theorem 1; related work; limitations | Establishes block-identifiability for multimodal contrastive learning under paired shared/private latent assumptions; limitations mention stochastic sharing, unknown dimensions and continuous-latent scope. | `VERIFIED RESULT` + `SOURCE-STATED`; high |
| Cai et al. 2504.10143 | Abstract; related work; main theorem/proof context; discussion | Shows cross-modal misalignment can be informative under its generative assumptions, weakening a simplistic “alignment only” premise. | `VERIFIED RESULT`; medium-high |
| Woodworth et al. 2002.09277 | Abstract; introduction; Theorem 1; regime comparison | Gives an exact lazy/rich transition in stylized homogeneous overparameterized models. It is a key antecedent, not a practical finite-network boundary. | `VERIFIED RESULT`; high |
| Yang–Hu 2011.14522 | Abstract; dynamical dichotomy; parameterization assumptions; conclusion | Characterizes infinite-width parameterizations that do or do not feature-learn. It does not settle finite-width crossover scales. | `VERIFIED RESULT`; high |
| Bordelon et al. 2409.17858 | Abstract; scaling-law derivation; limitations | Predicts feature-learning improvements, with limitations including MSE/SGD-style scope, learned features in an initial span, and unresolved finite-width discrepancies. | `VERIFIED RESULT` + `SOURCE-STATED`; medium-high |
| Bassetti et al. 2406.03260 | Abstract; model; exact Bayesian calculation; conclusions | Exact finite-width Bayesian deep-linear analysis provides concrete width-dependent feature-learning effects but in a narrow model family. | `VERIFIED RESULT`; medium-high |
| Chen et al. 2209.11215 | Abstract; introduction; main theorem; assumptions; discussion | Converts score-estimation accuracy to sampling accuracy under weak distributional assumptions; manifold and score-learning issues remain explicitly delicate. | `VERIFIED RESULT`; high |
| Benton et al. 2308.03686 | Abstract; theorem; proof overview; discussion | Establishes nearly ambient-dimension-linear convergence for diffusion under minimal assumptions with exact/approximate score access. | `VERIFIED RESULT`; high |
| Potaptchik et al. 2410.09046 | Official COLT page/PDF; abstract; main result; assumptions | Establishes linear intrinsic-dimension dependence for diffusion under a manifold hypothesis and argues sharpness. This closes a broad “intrinsic dimension for diffusion” gap. | `VERIFIED RESULT`; high |
| Pi et al. 2026 | Official ICML forum/PDF; abstract; introduction; model; rate summary | Derives intrinsic-dimension, near-minimax flow-matching-transformer rates under a linear-subspace manifold model, for multiple flow orders. Direct counterevidence to a broad flow-manifold gap. | `VERIFIED RESULT`; high |
| Gibbs–Candès 2208.08401 | Abstract; introduction; arbitrary-shift setup; local-regret result; limitations | Online conformal methods can give long-run calibration/local-regret control under arbitrary shifts, but informativeness and structural minimaxity are separate. | `VERIFIED RESULT`; high |
| Prinster et al. 2405.06627 | Abstract; construction theorem; discussion; limitations | Validity constructions exist for any joint distribution, but the general construction has factorial complexity and depends on distributional information. | `VERIFIED RESULT` + `SOURCE-STATED`; high |
| Jia et al. 2403.17091 | Official COLT PDF/page; abstract; characterization theorem; comparisons | Characterizes the role of state aggregation and trajectory data for offline OPE via aggregated concentrability. It removes a broad OPE-coverage question from the shortlist. | `VERIFIED RESULT`; high |
| Golowich–Moitra 2406.11686 | Abstract; main upper/lower bounds; discussion/open question | Gives matching square-root-order dependence on inherent Bellman error in its setting and explicitly leaves the optimal-comparator dependence as a sharper question. | `VERIFIED RESULT` + `SOURCE-STATED`; high |
| Dohmatob et al. 2402.07043 | Abstract; main tail-scaling results; clean/synthetic mixing analysis; discussion | Recursive synthetic training changes tail scaling; adding real data can alter or avoid the degradation depending on mixing. | `VERIFIED RESULT`; high |
| Gerstgrasser et al. 2404.01413 | Abstract; accumulation setup; Theorem 1; related/concurrent work | Accumulating real data rather than replacing it changes collapse behavior and can prevent the previously claimed inevitability. | `VERIFIED RESULT`; high |
| Azar et al. 2310.12036 | Abstract; introduction; preference-link assumptions; ΨPO/IPO results; discussion | Analyzes preference optimization beyond a single link and motivates robust objectives; explicitly discusses Bradley–Terry misspecification/overfitting. | `VERIFIED RESULT`; high |
| Chen et al. 2405.19534 | Abstract; main ranking-error theorem; reference-policy dependence; limitations | Shows common preference-learning algorithms need not recover rankings and quantifies reference-policy effects in its model. | `VERIFIED RESULT`; high |
| Cho et al. 2505.06273 | Official ICML page; abstract; method/result summary | Policy labels address a likelihood mismatch left by preference-only data. This is direct collision evidence for broad identifiability formulations. | `VERIFIED RESULT`; medium-high |

## Excluded or unresolved records

- **Anonymous ICLR 2026 manuscript, “Statistical and Structural Identifiability in Self-Supervised Learning.”** PDF passages were inspected as collision context, but the indexed status/author record was inconsistent and the accessible PDF remained anonymous. It is not in `references.bib` and cannot carry a core claim until identity/status are reconciled.
- Search-result snippets without a primary page/PDF were discovery aids only. They are not cited as theorem evidence.
- No paywall blocked a retained critical source. Several OpenReview PDF endpoints intermittently returned challenge/error pages; alternate official forum pages or arXiv/PMLR copies were used when available and failures are recorded in `SEARCH_LOG.md`.

## Phase 1.5 additions and corrections — 2026-08-08

The ledger now contains **88 unique BibTeX identities**. The following sources are gap-decisive and received primary-text inspection; arXiv identity and formal venue status are reported separately.

| Gap | Source and verified status | Sections/results inspected | Evidence role / confidence |
|---|---|---|---|
| G01 | Goddard et al., ICML 2025 (official PMLR) | abstract, setup, empirical phase diagram and conclusion | OOD task-family transition; `CONTENT-CHECKED`, high on status/result, empirical not theorem |
| G02 | Di et al., arXiv 2510.03199; ICLR 2026 | model; Thms. 4.1, 4.2, 5.1, 6.1; discussion | direct minimax upper/lower collision; `VERIFIED RESULT`, high |
| G03 | Lyu--Fu, ICML 2022 | model, finite-sample framework, Thm. 3.8 | finite-sample identification bound; `VERIFIED RESULT`, high |
| G03 | Sun et al., NeurIPS 2025 | model and Thms. 4.2--4.5 | misalignment failure and filtering recovery; `VERIFIED RESULT`, high |
| G03 | Nelson et al., arXiv 2603.11970 / ICLR 2026 | abstract, definitions and main near-identifiability results | resolves former anonymous identity; `VERIFIED IDENTITY/RESULT`, medium-high |
| G03 | Han--Matthes--Shen, arXiv 2602.23785 preprint | abstract, setup and main finite-sample subspace result | multiview formulation collision; medium-high |
| G04 | Ben Arous--Erdogdu--Vural--Wu, arXiv 2508.03688 preprint | setup; Thms. 1--2; corollary/risk scaling | width/time/step/sample joint scaling; `VERIFIED RESULT`, high |
| G04 | Bordelon--Pehlevan, NeurIPS 2023; arXiv 2304.03408 | finite-width DMFT fluctuation analysis and prediction variance results | formal venue correction and finite-width antecedent; `VERIFIED STATUS/RESULT`, high |
| G04 | Girardin et al., arXiv 2606.28242 preprint | setup and joint generalization phase diagram | direct width--data collision; `VERIFIED RESULT`, medium-high |
| G05 | Damsholt--Frellsen--Ditlevsen, arXiv 2602.03789 preprint | abstract and path-conversion results | stochastic-interpolant formulation continuation; medium |
| G06 | Zecchin et al., arXiv 2501.11413; ISIT 2025; DOI 10.1109/ISIT63088.2025.11195484 | setup; Assumptions 2--3; Prop. 1; Thm. 1 | weighted-CRC reliability and informativeness; `VERIFIED RESULT`, high |
| G06 | Hu--Wu--Xia--Zou, arXiv 2512.07770; ICLR 2026 | COP definition; Prop. 1; Thms. 1--3; Prop. 2 | online quantile-loss regret and coverage; `VERIFIED RESULT`, high |
| G06 | Liang--Ren--Chen, arXiv 2602.16537 preprint | Eqs. 11--13; Thms. 3.1--3.2, 4.1--4.2; Def. 4.1 | matching minimax **coverage-error** regret, not set size; `VERIFIED RESULT`, high |
| G06 | Zhou--Fathony--Nguyen--Sesia, arXiv 2606.14909 preprint | audit model; Prop. 3.1; Thm. 3.2 | audited group-conditional coverage; `VERIFIED RESULT`, high |
| G07 | Golowich--Moitra, RLJ 1 (2024), 302--341; RLC 2024; arXiv 2406.11686 | Assumptions 2.1--2.3; Def. 2.2; Thms. 3.1, 4.1; page-4 open question | exact comparator fork and venue restoration; `VERIFIED RESULT` + `SOURCE-STATED`, high |
| G08 | Feng et al., ICLR 2025 | theoretical model, verifier proxy conditions, conclusion | verification boundary; `VERIFIED RESULT`, high |
| G08 | Fu et al., NeurIPS 2025 | finite-sample recursive bounds and self-verification result | direct collapse-prevention collision; `VERIFIED RESULT`, high |
| G08 | Yi et al., arXiv 2510.16657 preprint | Thms. 3.1 and 4.1 | exact one-step bias--variance and long-run contraction; `VERIFIED RESULT`, high |
| G09 | Tse--Thomas--Niekum, RLJ 6 (2025), 1455--1479; RLC 2025 | POSTPI/HCPI-HF setup; Thm. 5.2 and guarantee | safe-improvement route under correct link; `VERIFIED RESULT`, high |

### Corrected exclusions/statuses

- The former anonymous G03 record is no longer excluded: author/title/arXiv identity is Nelson, Fumero, Karaletsos and Locatello, arXiv 2603.11970; official ICLR 2026 record was found.
- Golowich--Moitra is no longer represented as an arXiv-only `@misc`; the RLJ article and RLC presentation status are primary.
- Liang et al., Zhou et al., Ben Arous et al., Girardin et al., Han et al., Damsholt et al. and Yi et al. remain preprints unless a formal venue is explicitly listed above.

## Phase 1.6 G07 terminal additions — 2026-08-08

All gap-critical entries below were inspected in primary proceedings, official PDFs or arXiv full text. Error parameters were normalized before comparing exponents.

### Theorem-equivalence and proof sources

| Source and verified status | Sections/results inspected | G07 relation / confidence |
|---|---|---|
| Munos, AAAI 2005 | Theorem 1 and AVI residual definition | linear unsquared $L_p$ residual under planning/all-policy concentrability; stronger access, `INCOMPARABLE`; high |
| Munos--Szepesvári, JMLR 2008 | Theorem 2; Eq. (25); inherent Bellman residual | generative FVI and all-policy future-state concentrability; `INCOMPARABLE`; high |
| Zanette et al., ICML 2020 | Definition 1; Theorems 1--2 | same low-IBE family, linear unsquared-IBE online regret and lower bound; online data model; high |
| Zanette--Wainwright--Brunskill, NeurIPS 2021 | Theorems 1--2; restricted-closedness definition | linear error under closure over all actor policies, a stronger assumption; high |
| Zhan et al., COLT 2022 | Theorem 16; Corollary 18; Appendix A error definitions | value/density-ratio approximation, not IBE; `INCOMPARABLE`; high |
| Nguyen-Tang--Arora, NeurIPS 2023 | Theorems 1--3; misspecification aggregation | restricted closure over induced policies; stronger than low IBE; medium-high |
| Zhou, AISTATS 2024 | Theorem 2; Propositions 2--3 | apparent square root is of a squared $L_2$ error; extra sparse/factored structure; high |
| Golowich--Moitra, COLT 2024 | official full text and bibliography | exact Bellman completeness, online, zero positive IBE; also verified as a false Scholar citation edge; high |
| Liu--Snyder--Wei, arXiv 2602.12107v2 | Theorems 1--2; exact realizability/completeness and optimal-policy coverage | important exact-$Q^\star$ hardness neighbor, no positive-IBE exponent; `INCOMPARABLE`; high |
| Liang--Cheng--Sinclair--Du, ICLR 2026 | Appendix C.3 and agnostic regret term | linear IBE term only under online exogenous anchor-span structure; `INCOMPARABLE`; medium-high |
| Nabati et al., ICLR 2026 | zero-IBE spectral representation result; full-text citation search | no anchor citation and no positive-IBE theorem; `ADJACENT-ONLY`; high |
| Tkachuk--Szepesvári--Tan, COLT 2026 | main policy-evaluation/optimization guarantees | trajectory data, all-policy concentrability and exact $q^\pi$ realizability; `INCOMPARABLE`; high |
| Golowich--Moitra, RLJ/RLC 2024 anchor | Lemma B.1; Corollaries B.2--B.3; Lemma B.4; Theorem C.6; Lemma C.7; Theorem 3.1 proof; Appendix D / Lemmas D.1--D.2 | upper $\varepsilon_{BE}/\sigma$ smoothing derivative loss and lower hidden-bit/coverage construction located exactly; `VERIFIED PROOF DEPENDENCY`; high |

## Phase 2 G07 preliminary idea-collision checks — 2026-08-08

This is a **targeted preliminary check of new Phase-2 formulations**, not a repeat of the Phase 1.6 anchor audit and not a novelty certificate. Venue metadata below was cross-checked against official PMLR/NeurIPS pages and, where useful, arXiv/DBLP records. Six new BibTeX identities were added; Liu--Snyder--Wei was already present. The bibliography contains 113 mechanically verified unique keys.

| Idea(s) checked | Source and verified status | Sections/results inspected | Collision disposition |
|---|---|---|---|
| G07-I03 decision margin | Hu--Kallus--Uehara, COLT 2021, PMLR 134 | official abstract/result summary; fast regret rates controlled by decision noise | `HIGH-RISK NEIGHBOR`: establishes offline-RL margin/noise fast rates, but not the proposed uniform-IBE exponent curve under feature-mean coverage |
| G07-I03 decision margin | Chen--Jiang, UAI 2022, PMLR 180 | official abstract; value-gap mechanism; version-space pessimism under value/density-ratio realizability | `HIGH-RISK NEIGHBOR`: positive gaps under different representation assumptions; prevents claiming margin mechanisms as new in general |
| G07-I03 decision margin | Wang--Cui--Du, NeurIPS 2022 | official proceedings abstract; gap-dependent upper/lower rates under optimal-policy and uniform optimal-policy coverage | `HIGH-RISK NEIGHBOR`: direct gap-rate antecedent, but no positive-IBE exponent interpolation in the frozen setting |
| G07-I03 and I05 | Liu--Snyder--Wei, arXiv 2602.12107v2 | abstract; results overview; Ordec definition/equations (1)--(2); value-gap Theorem 3; curved-boundary Theorem 4 | I03 remains only as an IBE-specific matching exponent target; I05 is `FATAL COLLISION` because the robust compatible-model decision game is already formalized more generally |
| G07-I04 occupancy geometry | Neu--Okolo, AISTATS 2025, PMLR 258 | official abstract; feature-occupancy optimization and single-direction covariance coverage claim | `MEDIUM-HIGH NEIGHBOR`: forces I04 to prove a tangent/order-of-contact principle not equivalent to standard feature coverage |
| G07-I06 comparator interpolation | anchor arbitrary-comparator theorem plus the three gap papers above | comparator and gap formulations searched directly; no source found with a nonadditive `Delta`--IBE exponent law | `NO DIRECT COLLISION FOUND IN TARGETED CHECK`; absence is qualified; additive `+Delta` consequences are below the card's kill floor |
| G07-I07 stat--comp separation | Kane--Liu--Lovett--Mahajan, COLT 2022, PMLR 178 | official abstract; Unique-SAT reduction; interactive/query information model; exact linear optimal value functions | `INCOMPARABLE HARDNESS BASIS`: genuine runtime separation, but it does not preserve the frozen offline tuple/IBE/coverage tuple |
| G07-I07 stat--comp separation | Liu--Mahajan--Kane--Lovett--Weisz--Szepesvári, COLT 2023, PMLR 195 | official abstract; rETH exponential hardness and round-based search game | `INCOMPARABLE HARDNESS BASIS`: strengthens runtime lower bounds in the different interactive linear-RL model; cannot support the proposed offline reduction |

### Generation consequences

- G07-I05 was marked `FAILED AT GENERATION`, rather than retained as a special case of a known robust-decision coefficient.
- G07-I07 was marked `FAILED AT GENERATION`, rather than extrapolating hardness across incompatible learner-information models.
- G07-I03 remains collision-sensitive: a uniform-gap result or a generic margin fast rate is already below the ICLR bar.
- G07-I04 remains conditional on proving that its order-of-contact statistic is not standard covariance/density coverage under new notation.
- G07-I06 remains speculative; the targeted absence of a direct interpolation theorem is not an innovation claim.

### Complete forward-citation union

| Work | Citation verification | Disposition |
|---|---|---|
| Anand--Karmarkar--Qu, NeurIPS 2025 | textual anchor citation verified | mean-field agent-subsampling error, not IBE; `ADJACENT-ONLY` |
| Golowich--Moitra, COLT 2024 | official PDF contains no anchor citation | Google Scholar false positive; zero-IBE online neighbor |
| Anand--Hoffmann--Liaw--Wierman, arXiv 2602.16196 | textual anchor citation verified | graphon/MARL subsampling; `ADJACENT-ONLY` |
| Ren--Xie, arXiv 2606.18531 | PDF p. 17 literature citation verified | trajectory-level supervision and statistical error; `ADJACENT-ONLY` |
| Anand--Karmarkar, arXiv 2603.03759 | anchor reference [100] verified | approximate Nash/mean-field subsampling; `ADJACENT-ONLY` |
| Che, arXiv 2508.07746 | survey tables/Section 6 verified | tutorial restatement; no new theorem |
| Golowich, MIT PhD thesis 2025 | reference [GM24c] and Chapter 8 reuse verified | zero-IBE author-lineage reuse; no fork answer |

### Phase 1.6 evidence decision

Three successful citation-index routes plus compensated failures, the complete seven-work union, two converged cross-formulation passes and theorem-level checks satisfy the frozen saturation rule. No `EQUIVALENT` or assumption-preserving `STRICTLY-STRONGER` result was found. Combined with the proof and five-role research-value audits, the source disposition is `SURVIVE-TO-IDEA-GENERATION` (high confidence on mappings, medium-high on defensible absence).

After the 19 Phase 1.6 additions, `references.bib` contains **107 unique identities** with no duplicate keys.

## Phase 3A G07 knockout collision audit — 2026-08-08

This was a **structure-targeted** search after the Round 1 protocol was frozen;
it was not a repetition of the general G07 novelty audit.  Queries combined the
anchor title/phrase `inherent Bellman error` with `optimal policy`, `margin`,
`occupancy transversality`, `local identifiability`, `comparator
suboptimality`, and `interpolation`.  Search-result snippets were used only for
discovery.  The theorem comparisons below rely on primary PMLR, NeurIPS, arXiv,
or journal pages/PDFs.

Three identities were added in this phase: Uehara--Kallus--Lee--Sun (NeurIPS
2023), Audibert--Tsybakov (Annals of Statistics 2007), and
Zanette--Wainwright (NeurIPS 2022).  Author order, title, year, venue/volume and
primary identifier were cross-checked across the official venue page plus
arXiv or DOI where available.  The bibliography now contains **116 mechanically
verified unique keys**.

| Idea | Closest theorem-level sources inspected | Exact difference and Round 1 collision disposition |
|---|---|---|
| G07-I01 exact upper | Golowich--Moitra RLJ/RLC 2024, Theorem 3.1 and optimal-comparator open question; Zanette--Wainwright NeurIPS 2022 comparator oracle inequality | The anchor retains `sqrt(epsilon_BE)`; BRO trades comparator value against test-space uncertainty and is not an optimality-induced linear unsquared-IBE certificate under anchor feature-mean coverage. `NO DIRECT COLLISION FOUND`; qualified absence only. |
| G07-I02 exact lower | Golowich--Moitra Appendix D lower family; Liu--Snyder--Wei 2026 optimal-policy-coverage hardness neighbor | The anchor comparator is nonoptimal; Liu--Snyder--Wei use exact realizability/completeness and a different robust-decision coefficient. Neither supplies a positive-IBE, covered-global-optimum square-root lower. `NO DIRECT COLLISION`, but the constructive feasibility probe failed all three mechanisms. |
| G07-I03 margin | Hu--Kallus--Uehara COLT 2021; Chen--Jiang UAI 2022; Wang--Cui--Du NeurIPS 2022; Uehara--Kallus--Lee--Sun NeurIPS 2023; Liu--Snyder--Wei 2026; Audibert--Tsybakov 2007 | Pointwise or `L2` `Q*` control, Q/density-ratio realizability, state-action/density coverage, or classification plug-in structure supplies the localization in these results. Frozen feature-mean comparator coverage does not. The proposed exponent is also the scalar minimizer of `epsilon/sigma + K sigma^(alpha+1)`. `FATAL LOGIC/MINIMUM-BAR FAILURE`, independently of literal collision. |
| G07-I04 transversality | Neu--Okolo AISTATS 2025 feature-occupancy optimization and covariance-direction coverage; standard density/covariance antecedents already mapped in Phase 1.6 | `kappa_*(r)` only measures angle to the data span. It omits covariance scale, does not quotient harmless optimal ties, and depends on the unknown occupancy body. It is not identical to Neu--Okolo's quantity, but the exact toy classes refute necessity and sufficiency. `FATAL CHARACTERIZATION FAILURE`. |
| G07-I06 interpolation | Golowich--Moitra arbitrary-comparator theorem; Zanette--Wainwright comparator oracle inequality; the margin/gap papers above | None derives a product between uniform IBE and the **global** comparator deficit. BRO's oracle tradeoff is value versus uncertainty, not `sqrt(epsilon_BE(epsilon_BE+Delta))`. `NO DIRECT COLLISION FOUND`, but this is not novelty evidence; global `Delta` fails the local-control gate and no matching lower mechanism survives. |

### Qualified negative-search statement

No primary result located by these formulation queries proves either the I01
cross-model optimality-rectangle lemma, the I02 exact-optimum square-root lower,
or the I06 geometric-mean law under the frozen tuple.  This is a search
non-result, not an open-problem certificate.  Round 1 dispositions rely on the
separate exact symbolic and logical probes, not on absence of search hits.

## Phase 3B G07-I01 targeted collision update — 2026-08-09

This update began only after the Phase 3B terminal protocol was frozen.  It is
restricted to the new objects exposed by the I01 formalization: cross-model
optimality rectangles, ambiguity-set regret diameter, compatible-world partial
identification, robust policy selection, one-sided Bellman certificates,
decision--estimation coefficients, and misspecified-control variational
inequalities.  It does not repeat the general G07 novelty search.  Search-result
snippets were used only for discovery; the comparisons below use primary venue
or arXiv records.

Three identities were added in this phase.  Author order, title, year, venue,
pages and persistent identifier were checked against the official AAAI or ICLR
record and the corresponding arXiv record where available.  Foster et al. is
recorded only with the arXiv status actually verified.  The bibliography now
contains **119 mechanically verified unique keys**.

| New I01 object | Closest primary source inspected | Field-level comparison and disposition |
|---|---|---|
| minimax regret over an ambiguity set of MDPs | Rigter--Lacerda--Hawes, AAAI 2021, DOI `10.1609/aaai.v35i13.17417` | Their input is an explicitly represented uncertain MDP; exact solution uses independent uncertainty, while dependent uncertainty is coupled/intractable and treated approximately.  This is a direct antecedent for the robust-regret **decision problem**, but not a tuple-only low-IBE/feature-mean rectangle theorem. `HIGH-RISK CONCEPTUAL NEIGHBOR`, not an assumption-preserving theorem collision. |
| compatible worlds and value variation under observational equivalence | Pace--Y\`eche--Sch\"olkopf--R\"atsch--Tennenholtz, ICLR 2024 | Delphic uncertainty is variation over observationally compatible hidden-confounding worlds and is used for pessimistic offline learning.  Its world model, identifiability obstruction and practical variational implementation differ from the anchor's fully observed low-IBE MDP class. `HIGH-RISK OBJECT NEIGHBOR`; it prevents presenting compatibility-set value diameter as new by itself. |
| decision--estimation coefficient / model-free minimax decision | Foster--Golowich--Qian--Rakhlin--Sekhari, arXiv 2211.14250 | The DEC framework turns estimation control into interactive decisions over a model class.  It supplies a general decision-theoretic vocabulary, not an offline fixed-tuple positive-IBE theorem under optimal feature-mean coverage.  Together with Liu--Snyder--Wei's offline Ordec, it means the I01 selector layer is not independently novel. `FRAMEWORK COLLISION AT SELECTOR LAYER`; only a new transition/IBE inequality could carry novelty. |
| feature-occupancy / variational optimization | Neu--Okolo, AISTATS 2025 | Their algorithm optimizes feature occupancies with an explicit optimization interface and coverage direction.  It does not construct the unknown compatible-model occupancy body required by I01 from frozen tuples. `ADJACENT-ONLY`, but it exposes the hidden-oracle gap in Route B. |
| anchor one-sided exact-optimum improvement | Golowich--Moitra, RLJ/RLC 2024; arXiv 2406.11686 | The anchor supplies the reward/common-dynamics base case motivation and the exact-optimal-comparator open fork, but not a transition-ambiguous cross-model rectangle or coherent selector. `NO DIRECT COLLISION`; source-stated gap is not evidence the proposed lemma is true. |
| exact-optimal partial-coverage robust decision | Liu--Snyder--Wei, arXiv 2602.12107v2 | Ordec already formalizes compatible-model decision/estimation tradeoffs under exact realizability/completeness.  It does not give a positive uniform-IBE linear rectangle in the frozen baseline. `HIGH-RISK NEIGHBOR`: an I01 result must contribute the missing IBE/transition inequality, not merely rename robust decision diameter. |

### Excluded discovery

An anonymously hosted OpenReview PDF titled around “Bellman--Whitney
Envelopes” appeared in phrase search, but no stable author, venue or public
record could be verified.  It is excluded from theorem comparison and from the
bibliography.  Search visibility is not an identity or result certificate.

### Collision verdict

No inspected primary source states the speculative I01 population inequality
under the exact frozen tuple.  That qualified negative result is **not selection
evidence**.  The selector and ambiguity-diameter layers have substantial robust
MDP, partial-identification and DEC/Ordec antecedents; therefore I01 reaches the
ICLR novelty bar only if it proves a genuinely new transition-sensitive
one-sided IBE inequality and an implementable tuple-only realization.  The
current formalization and route audits supply neither.
