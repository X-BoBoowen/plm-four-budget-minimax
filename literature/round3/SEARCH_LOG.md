# Phase 1R3 Search Log

All Round 3 searches below occurred after the protocol freeze at
`2026-08-09T14:45:33.6277704+08:00`.  The frozen hash was rechecked before
synthesis and matched.  Search non-results never carry a closure.

## Coverage summary

| Front | Two terminology families | Backward route | Forward/current route | Neighboring community | Formulation-query outcome | Coverage disposition |
|---|---|---|---|---|---|---|
| F01 RAG | statistical/excess-risk retriever--predictor; noisy ICL/query-dependent retrieval | local learning, nearest neighbors, Basu 2023 | Guo 2025; Bangachev et al. 2026 | sign rank, margin/communication complexity | direct neighbors appeared in all three focused query families | closed by G3/G4/G7, not by saturation |
| F02 model merging | task arithmetic/one-shot FedAvg; curvature/permutation/variance collapse | task arithmetic, model soups, Git Re-Basin, FedAvg | TMLR 2025; Lu et al. 2026 | federated optimization, information geometry | direct theorem neighbor in each family | closed by G4/G5/G7/G10 |
| F03 weak-to-strong | W2S/teacher--student mismatch; pseudolabel correction/self-training | co-training expansion, self-training, distillation | 2025 random features; 2026 linear models | boosting, semi-supervised and spectral theory | expansion, early-stopping and linear-dynamics neighbors found | closed by G3/G4/G7/G10 |
| F04 performative | performative/strategic distribution map; decision-dependent stochastic approximation | Perdomo 2020; stochastic approximation | Khorsandi 2025; Lee--Zrnic 2026 | variational inequalities, local asymptotic minimax | three dynamic/decomposition queries added no same-access theorem | local formulation saturated; closed independently by G4/G7/G10 |
| F05 Byzantine | robust aggregation/heterogeneity; poisoning/breakdown/no-attack accuracy | robust mean estimation; Fixing by Mixing | ICML 2025 tradeoff; JMLR 2026 poisoning bridge | robust statistics | focused queries returned matching bounds and bridges | local formulation saturated; closed by G2/G10 |
| F06 active/selective | strategic abstention/human labeler; exact learning/decision trees | induced abstention, faulty teachers, GBS | 2025--2026 decision-tree approximation | teaching dimension, combinatorial search | no new exact strategic-labeler theorem after three queries | closed by G1/G5/G7/G10 |
| F07 watermarking | undetectable/pseudorandom-code/edit-distance; public provenance/unforgeability/recoverability | PRFs, pseudorandom codes, statistical watermarks | STOC 2026 codes; 2026 robust signatures; coding limits | cryptography, coding theory | every proposed axis had a direct theorem neighbor | closed by G3/G4/G7/G10 |
| F08 adaptive evaluation | reusable holdout/leaderboard overfitting; contamination/canary/dynamic benchmark | Ladder, Thresholdout, adaptive data analysis | Oren, ConStat, DyePack; 2025--2026 concealment attacks | differential privacy, sequential testing/e-values | direct tests found, but with incompatible access | closed by G3/G5/G7 |
| F09 tool agents | tool calling/MCP agents; contracts/SMT/reach-avoid verification | Hoare logic, model checking, MDP certificates | 2026 ToolGate/solver-aided agent verification | formal methods, stochastic control | current theorem neighbors all assume a supplied model/specification | closed by G3/G4/G7/G10 |
| F10 self-play | no-regret/last iterate/exploitability; Markov-game/uncoupled learning | OGDA/OMWU, VI and game dynamics | Cai et al. 2025; Fiegel et al. 2026; noisy recurrence | dynamical systems, VIs, evolutionary games | average-to-last, memory and bandit-rate neighbors found | closed by G4/G7/G10 |
| F11 state-space models | formal-language/FSA expressivity; memory/length generalization | automata/finite semigroups; HiPPO/control | PD-SSM, SLiCE, temporal logic, 2026 width--precision | automata and temporal logic | all three focused queries found direct structural theorems | closed by G3/G7/G10 |
| F12 causal/invariant | invariant risk/causal representations; nonlinear ICA/grouped views | ICP, IRM, nonlinear ICA | 2024--2025 grouped/change-based CRL | inverse-problem identifiability, algebraic statistics | assumption-specific neighbors found; no learner-native boundary | closed by G3/G4/G6/G10 |

## Query-family register

The following formulation-focused strings record the decisive query families;
synonymous variants and exact-title/author queries were used to reach full text.

1. **F01:** `RAG optimal retrieval count bias variance theorem`; `retriever
   predictor excess-risk lower bound`; `embedding retrieval dimension margin
   lower bound`.
2. **F02:** `task arithmetic theorem heterogeneity`; `model merging error bound
   Hessian subspace`; `permutation symmetry linear-mode-connectivity merging
   theorem`.
3. **F03:** `W2S necessary sufficient expansion error bound`; `weak teacher
   strong student lower bound early stopping`; `teacher-student mismatch linear
   logistic theorem`.
4. **F04:** `partially performative path-length lower bound`; `dynamic regret
   decision-dependent distributions lower bound`; `endogenous exogenous shift
   identifiability performative prediction`.
5. **F05:** `Byzantine no-attack Pareto lower bound`; `heterogeneity breakdown
   necessary sufficient`; `Byzantine data-poisoning equivalence lower upper`.
6. **F06:** `strategic abstaining labeler randomized lower bound`; `effective
   version space computational hardness`; `human-AI substitution optimal
   decision tree approximation`.
7. **F07:** `secret-key watermark adaptive-query soundness completeness`;
   `constant-alphabet edit-distance pseudorandom code entropy`; `public
   detection unforgeability recoverability collusion`.
8. **F08:** `sequential hypothesis test adaptive benchmark anytime-valid`;
   `exchangeability permutation test contamination log likelihood`; `sentinel
   backdoor benchmark exact false-positive`.
9. **F09:** `finite-horizon tool-call error accumulation martingale`; `tool
   trace LTL SMT MDP certificate`; `fallible verifier false-positive
   false-negative sequential composition`.
10. **F10:** `noisy self-play invariant measure recurrence concentration`;
    `average-to-last iterate dynamic regret`; `historical opponent mixture
    population self-play exploitability`.
11. **F11:** `diagonal SSM FSA lower bound`; `transition matrix structure
    optimal state dimension`; `fixed-precision SSM temporal logic
    characterization`.
12. **F12:** `invariance sufficiency necessary identifiable theorem`; `known
    equivalence classes invariant blocks nonidentifiability`; `minimal
    assumptions invariant causal representation counterexample 2025`.

## Full-text and status policy

- All decisive peer-reviewed anchors in `SOURCE_LEDGER.md` were inspected at
  the listed definition/theorem locus.  Current preprints were inspected in
  full when they were decision-relevant and remain labeled as preprints.
- Blocked OpenReview landing pages were replaced with proceedings, arXiv or
  publisher full text.  No blocked document became a reason to preserve a
  record.
- Local saturation is claimed only for the exact formulation strings noted in
  F04--F06.  Other fronts were closed by a positive fatal gate or direct
  collision before saturation could matter.
- At least six formulations are new relative to the prior systematic scans;
  none is the G07 selector, routing-proxy boundary, minimal-history quotient or
  scalar-exposure/commutator object.
