# TB-1 Search Log

**Frozen protocol:** `literature/tb1/SEARCH_PROTOCOL.md`  
**Execution date:** `2026-08-10` (`Asia/Shanghai`)  
**Status:** `CLOSED AT EARLIEST RETAINED-LEAD STOP; NO REOPENING`

## Budget accounting

| Item | Used | Frozen cap | Disposition |
|---|---:|---:|---|
| Discovery batches | 11 | 12 | `B01`--`B11` completed; `B12` not submitted |
| Discovery queries | 33 | 36 | three per completed batch |
| Collision batches | 3 | 3 | one per provisional object |
| Collision queries | 12 | 12 | four mechanical templates per object |
| Total batches | 14 | 15 | within cap |
| Total queries | 45 | 48 | within cap |
| Retained title/abstract leads | 24 | 24 | earliest-stop trigger |
| Primary full-text opens/attempts | 7 | 12 | includes one locator mismatch and one official-PDF parse failure |
| Theorem-level extractions | 3 | 6 | no quota filling |
| Complete Source Objects | 3 | 3 | frozen simultaneously after acquisition |

The global retained-lead cap was reached after completing `B11`. Under the
frozen rule, acquisition stopped after that batch. `B12` was not run. Search
non-hit, page failure, and unused full-text/theorem allowances did not create
replacement capacity.

## Discovery-batch record

The exact query strings are immutable in `SEARCH_PROTOCOL.md`; this log records
their outcomes without paraphrasing them into new queries.

| Batch | Queries | Result-level record |
|---|---:|---|
| `B01` | 3 | Retained recent optimization sources including Gauss--Newton, neural-PDE optimization, and loss-landscape leads. |
| `B02` | 3 | Retained optimization failure/necessity neighbors; no exact same-interface boundary certified from snippets. |
| `B03` | 3 | Retained Adam/generalized-smoothness and training-dynamics leads. |
| `B04` | 3 | Retained the PAC in-context-learning source and transformer/ICL neighbors. |
| `B05` | 3 | Retained ICL failure/necessity neighbors; several results lacked an eligible theorem/venue/interface match. |
| `B06` | 3 | Retained attention/ICL boundary neighbors; no snippet was treated as a theorem certificate. |
| `B07` | 3 | Retained score-model robustness/approximation and flow-matching leads. |
| `B08` | 3 | Retained denoising, Wasserstein convergence, and minimal-assumption diffusion leads. |
| `B09` | 3 | Retained KL and high-order flow-matching theorem leads; none was elevated after source triage. |
| `B10` | 3 | Retained online-learning and sequential-adaptation leads. |
| `B11` | 3 | Retained OOD, temporal-difference, and online-data leads; retained-lead cap reached after this batch. |
| `B12` | 0 | Not executed because the earlier frozen stop rule had fired. |

## Retained-lead ledger (discovery order, grouped)

The 24 retained slots consisted of potentially eligible unique title/abstract
records available before the cap. The strongest accessible examples included:

1. *Rethinking Gauss-Newton for learning over-parameterized models*.
2. *Global Convergence of Adjoint-Optimized Neural PDEs*.
3. *Loss Landscape Characterization of Neural Networks without Over-Parametrization*.
4. *Convergence of Adam Under Relaxed Assumptions*.
5. *Phase diagram of early training dynamics in deep neural networks*.
6. *The Learnability of In-Context Learning*.
7. OpenReview transformer/ICL lead `7Gfheg6seM`.
8. OpenReview transformer/ICL lead `WCVMqRHWW5`.
9. *Score-based generative models are provably robust: an uncertainty quantification perspective*.
10. *Approximation and Generalization Abilities of Score-based Neural Network Generative Models for Sub-Gaussian Distributions*.
11. *Wasserstein Convergence Guarantees for a General Class of Score-Based Generative Models*.
12. *Optimal Denoising in Score-Based Generative Models: The Role of Data Regularity*.
13. *O(d/T) Convergence Theory for Diffusion Probabilistic Models under Minimal Assumptions*.
14. *High-Order Flow Matching: Efficient Sampling via Source and Target Distributions*.
15. *Theoretical Guarantees in KL for Diffusion Flow Matching*.
16. *Evaluating the Design Space of Diffusion-Based Generative Models*.
17. *Smoothed Online Learning for Prediction in Piecewise Continuous Dynamical Systems* (`Izt7rDD7jN`).
18. *The Importance of Online Data* (`HBj86RMdZ8`).
19. *Online Bernstein--von Mises Theorem*.
20. *On the Learnability of Out-of-Distribution Detection*.
21. *Almost Sure Convergence of Linear Temporal Difference Learning with Arbitrary Features*.
22. *When More Data Doesn't Help: A No-Free-Lunch Theorem for ...* (`KFIW6LOeT1`; title truncated at source index).
23. *Gradient Equilibrium: A Unified Perspective on Optimization Dynamics*.
24. One additional unique result retained under the frozen first-two-per-query rule and rejected at title/abstract triage because allowed-venue/theorem identity could not be verified.

Item 24 is deliberately not reconstructed after the fact: the search interface
did not expose a stable complete bibliographic record in the retained output.
It consumed its frozen slot and supplied no scientific credit.

## Full-text access record

| Order | Primary item | Outcome |
|---|---|---|
| 1 | NeurIPS 2023 PDF locator | Locator resolved to *Recovering Simultaneously Structured Data via Non-Convex IRLS*; logged as a conservative open, outside the intended stratum, not used. |
| 2 | Arbel--Menegaux--Wolinski | Official NeurIPS PDF opened; Proposition 3 extracted. |
| 3 | Li--Rakhlin--Jadbabaie | Official NeurIPS PDF opened; Assumption 2 and Theorem 4.1 extracted. |
| 4 | Early-training phase diagram | Official NeurIPS PDF opened; no eligible single assumption boundary promoted. |
| 5 | Wies--Levine--Shashua | Official NeurIPS PDF opened; Assumption 2 and Theorem 2 extracted. |
| 6 | Adjoint-optimized neural PDEs | Official JMLR PDF opened; remaining lift was a standard learning-rate/locality issue, so no Source Object. |
| 7 | Loss-landscape characterization | Official PDF open attempted; parser rejected the payload. Failure was not treated as evidence and no replacement was authorized. |

## Collision batches

For `TB1-S01`, `TB1-S02`, and `TB1-S03`, the four frozen template queries were
instantiated literally from the provisional fields. `S01` surfaced the source
itself and the concurrent NeurIPS 2023 paper *Convex and Non-convex
Optimization Under Generalized Smoothness*. That neighbor contains a critical
`rho=2` lower-bound boundary for GD/SGD, not the frozen Adam theorem. `S02` and
`S03` surfaced their source papers and broad neighbors but no direct
same-interface theorem in the returned results. These non-hits confer no
novelty credit. Detailed comparisons are in `COLLISION_MATRIX.md`.

## Integrity statement

No query was added, rewritten for favorable results, or run after the retained
lead stop. No theorem was proved; no probe, counterexample construction,
symbolic calculation, solver call, numerical experiment, or ML experiment was
performed.
