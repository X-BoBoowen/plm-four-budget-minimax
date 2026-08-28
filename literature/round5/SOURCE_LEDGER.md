# Phase 1R5A Source Ledger

## Verification convention

`PRIMARY-FULL` means the complete paper and theorem/definition locus were read
from the authors' arXiv HTML/PDF or official proceedings page.  `PRIMARY-META`
means author/title/year/identifier were cross-checked against arXiv Atom,
Crossref or DBLP.  Search snippets are discovery aids only and never support a
closure.  The OpenReview notes endpoint presented a browser-verification page;
therefore the PI-supplied ICLR 2026 labels are recorded but not independently
promoted beyond the public arXiv/DBLP status.  This venue-indexing limitation is
not decision-critical because all relevant theorem text was available.

## Cluster A — exact and stagewise data attribution

| ID | Source and verified metadata | Full-text locus used | Status and intake consequence |
|---|---|---|---|
| `A1` | Lee, Smith, Adam, Hoogland, *Influence Dynamics and Stagewise Data Attribution*, arXiv:2510.12071, first posted 2025-10-14, v2 2026-06-09 | §§2.2--2.3 define classical/Bayesian influence and stagewise influence; §3 and App. C.3 compare with leave-one-out in a toy model | `PRIMARY-FULL`; no exact finite ranking or necessary-and-sufficient retraining theorem |
| `A2` | Ren, Xie, Yang, Ding, Hu, Wang, *Evaluating Data Influence in Meta Learning*, arXiv:2501.15963, 2025 | Theorems 4.1, 4.3, 4.5--4.7 and Proposition 4.8 give task/instance influence formulas inside a bilevel model | `PRIMARY-FULL`; influence formulas are local/perturbative, not exact finite case deletion |
| `A3` | Allen, *The Relationship Between Variable Selection and Data Agumentation and a Method for Prediction*, Technometrics 16(1):125--127, 1974, DOI 10.1080/00401706.1974.10489157 | PRESS/case-deletion identity for linear least squares | `PRIMARY-META`; exact leave-one-out in linear regression is classical |
| `A4` | Koh and Liang, *Understanding Black-box Predictions via Influence Functions*, ICML 2017, arXiv:1703.04730 | influence as infinitesimal upweighting through the inverse empirical Hessian | `PRIMARY-FULL`; establishes the local comparator, not finite deletion equality |
| `A5` | Shi et al., *Accumulative SGD Influence Estimation for Data Attribution*, arXiv:2510.26185, 2025 | Definitions of counterfactual SGD/SGD influence; Theorems 4.1--4.2 and App. C/D error results | `PRIMARY-FULL`; cross-step recurrence and estimator error are already explicit |
| `A6` | Deng et al., *How Faithful Is Trajectory-Based Data Attribution? Error Sources, Remedies, and Practical Guidelines*, arXiv:2605.18814, 2026 | Proposition 1 tracks AdamW state; Proposition 2 decomposes update-estimation error | `PRIMARY-FULL`; 2026 current check occupies generic trajectory-error framing |
| `A7` | Lee et al. (`A1`) and Shi/Deng (`A5`/`A6`) backward references to static IF, TracIn and SGD-influence | cited formulations and recurrence/error decompositions | `PRIMARY-FULL`; no unoccupied exact order-commutator object was found |

## Cluster B — truncated support and finite automata

| ID | Source and verified metadata | Full-text locus used | Status and intake consequence |
|---|---|---|---|
| `B1` | Bhattamishra, Blunsom, Kanade, *Hardness of Learning Regular Languages in the Next Symbol Prediction Setting*, arXiv:2510.18634, 2025 | Definition in §2.1; Lemmas 3.2--3.3; Theorem 3.4; Corollary 3.4.1 | `PRIMARY-FULL`; finite padded reduction transfers cryptographic hardness to positive-example NSP learning |
| `B2` | Angluin, *Learning Regular Sets from Queries and Counterexamples*, Information and Computation 75(2):87--106, 1987, DOI 10.1016/0890-5401(87)90052-6 | exact `L*` membership/equivalence-query learning | `PRIMARY-META`; canonical positive access cell |
| `B3` | Kearns and Valiant, *Cryptographic Limitations on Learning Boolean Formulae and Finite Automata*, JACM 41(1):67--95, 1994, DOI 10.1145/174644.174647 | weak-learning hardness used by `B1` Theorem 3.1 | `PRIMARY-META`; canonical negative ancestor under cryptographic assumptions |
| `B4` | Weiss, Goldberg, Yahav, *Learning Deterministic Weighted Automata with Queries and Counterexamples*, NeurIPS 2019, arXiv:1910.13895 | §4 algorithm; Theorem A.1; Theorem A.5; Corollaries A.6/A.8 | `PRIMARY-FULL`; conditional-probability observations plus local tolerance already define the noisy PDFA extraction cell |
| `B5` | Daviaud and Johnson, *Feasability of Learning Weighted Automata on a Semiring*, LMCS 21(3:15), 2025, arXiv:2309.07806 | Theorem 2.7 and §§3--5 classify guessability and algorithmic effectiveness | `PRIMARY-FULL`; finite linear systems do not automatically give effective exact learning over a semiring |
| `B6` | Ye et al., *Analyzing Robustness of Angluin's L* Algorithm in Presence of Noise*, LMCS 20(1:22), 2024, arXiv:2306.08266 | §2 noise models, §3 experiments, §4 random-language theorems | `PRIMARY-FULL`; robust-learning evidence is noise-model dependent, not an exact top-`p` support theorem |
| `B7` | Lacroce, Panangaden, Rabusseau, *Extracting Weighted Automata for Approximate Minimization in Language Modelling*, ICGI/PMLR 153:92--112, 2021, arXiv:2106.02965 | Theorems 3.1--3.3 and 4.1--4.2 | `PRIMARY-FULL`; approximate Hankel/WFA minimization uses a different target from exact truncated support |

## Cluster C — bilevel and truncated hypergradients

| ID | Source and verified metadata | Full-text locus used | Status and intake consequence |
|---|---|---|---|
| `C1` | Wu, Gong, Hao, Liu, *Bilevel Optimization with Lower-Level Uniform Convexity: Theory and Algorithm*, arXiv:2603.00027, 2026 | Theorem 4.1, Lemmas 4.2/B.2/B.4/B.5/B.6, Theorem 5.1 | `PRIMARY-FULL`; Lemma B.6 is already a necessary-and-sufficient differentiability boundary |
| `C2` | Chen, Xu, Zhang, *On Finding Small Hyper-Gradients in Bilevel Optimization: Hardness Results and Improved Analysis*, COLT/PMLR 247:947--980, 2024, arXiv:2301.00712 | general-convex discontinuity/lack-of-stationary-point hardness used by `C1` | `PRIMARY-FULL`; negative ancestor for general lower-level convexity |
| `C3` | Shaban, Cheng, Hatch, Boots, *Truncated Back-propagation for Bilevel Optimization*, AISTATS/PMLR 89:1723--1732, 2019, arXiv:1810.10667 | Proposition 3.1; Lemma 3.2; Theorems 3.3--3.5; Proposition 3.6 | `PRIMARY-FULL`; supplies truncation error, descent conditions, convergence and a failure construction |
| `C4` | Grazzi, Franceschi, Pontil, Salzo, *On the Iteration Complexity of Hypergradient Computation*, ICML/PMLR 119:3748--3758, 2020, arXiv:2006.16218 | contraction-based reverse/implicit differentiation iteration complexity | `PRIMARY-FULL`; occupies generic condition-number/truncation complexity comparisons |
| `C5` | Giovannelli, Kent, Vicente, *Inexact Bilevel Stochastic Gradient Methods for Constrained and Unconstrained Lower-Level Problems*, arXiv:2110.00604, 2021 | convergence framework includes inexact lower solutions, adjoint solves and truncated Neumann series | `PRIMARY-FULL`; broad inexact-hypergradient error accounting already exists |
| `C6` | Ji and Liang, *Lower Bounds and Accelerated Algorithms for Bilevel Optimization*, JMLR 24(22):1--56, 2023, arXiv:2102.03926 | quadratic lower-bound constructions and matching accelerated regimes | `PRIMARY-FULL`; adjacent quadratic lower-complexity community |
| `C7` | Ji, *Lower Complexity Bounds for Nonconvex-Strongly-Convex Bilevel Optimization with First-Order Oracles*, arXiv:2511.19656, accepted ICML 2026 per author metadata | first-order-oracle lower complexity | `PRIMARY-FULL`; 2025--2026 current check, different target from fixed-instance hypergradient sign |

## Venue/status discrepancy note

For `A1`, `A2`, `B1` and `C1`, the PI prompt calls the works ICLR 2026.
ArXiv Atom and DBLP currently verify the manuscripts and metadata but list only
CoRR/arXiv records; OpenReview automated metadata was inaccessible.  No card is
parked on this discrepancy because the complete theorem text needed for every
decision was available and the venue label does not change any collision or
standard-mathematics conclusion.
