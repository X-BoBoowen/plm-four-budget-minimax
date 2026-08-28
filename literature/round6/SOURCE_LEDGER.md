# Phase 2R6 Source Ledger

**Cutoff checked:** 2026-08-09.  **Purpose:** generation-stage theorem-level
screen only.  Identity verification follows the project's source hierarchy:
publisher/proceedings or arXiv primary record for the manuscript, with a second
metadata surface (OpenReview, PMLR, DBLP or DataCite DOI) when available.
Search non-hits do not confer novelty.

| Key | Primary source and identity check | Exact result inspected | Round-6 use | Status/caveat |
|---|---|---|---|---|
| `ramani2026optimizerdependence` | arXiv:2605.29387 v1, Ramani & Jain, submitted 2026-05-28; arXiv DataCite DOI; accepted HiLD @ ICML 2026 stated in manuscript | Sec. 2.3 Prop. 2.1 is explicitly “Spectral Heuristic—Informal”; random-feature experiments report optimizer-dependent fitted width exponents; Sec. 5 asks for closed form and feature-learning extension | closest current phenomenon for R6-P01 | full arXiv HTML inspected; workshop result, not a formal boundary theorem |
| `volkova2026robustscalingoptimizers` | arXiv:2602.07712 v2, Volkova, Safaryan, Lampert & Alistarh, 2026-02-24 revision; DataCite DOI | shared empirical exponents with optimizer-specific rescaling; Thm. 6.3/C.4 derive approximation/optimization phases for GD on a fixed infinite-dimensional quadratic | opposite live explanation and closest theorem for R6-P01 | full arXiv HTML inspected; theorem does not analyze sample-dependent preconditioners |
| `bahri2021explainingscaling` | arXiv:2102.06701, Bahri et al.; arXiv/DataCite identity | four variance/resolution-limited scaling regimes; kernel spectral explanation | backward ancestor for R6-P01 | optimizer fixed/absent from target boundary |
| `maloney2022solvablescaling` | arXiv:2210.16859, Maloney, Roberts & Sully; arXiv/DataCite identity | solvable joint data/random-feature model and scaling-law breakdown | model ancestor for R6-P01 | not an optimizer characterization |
| `bordelon2024dynamicalscaling` | ICML 2024, PMLR 235:4345--4382, Bordelon, Atanasov & Pehlevan; PMLR plus arXiv:2402.01092 | random-feature GD scaling in time, data and width; resolvent/dynamical analysis | proof-method ancestor for R6-P01 | GD-focused; no inspected iff over preconditioners |
| `zhao2026optimizerchoice` | ICLR 2026 Poster, OpenReview id 9EPYWJrib1; arXiv:2602.16642, Zhao, Cheng, Masarczyk & Lucchi | NC0 necessary condition; distinct SGD, SignGD with coupled decay and SignGD with decoupled decay dynamics; AdamW-like decoupled case can block NC | direct-neighbor screen for R6-RS02 | venue and arXiv identities agree; central explanation already occupied |
| `zhou2022nclandscape` | ICML 2022, PMLR 162:27179--27202, Zhou et al. | global landscape of balanced unconstrained features under MSE; global minimizers are NC solutions and other critical points are strict saddles | backward NC ancestor | objective/optimizer scope differs from Zhao but does not rescue RS02 floor |
| `yang2026gradientsimilarity` | arXiv:2601.21577 v2, Yang et al., 2026-05-13 revision | parameter-wise gradient-similarity decomposition and collaborative/conflicting parameters for knowledge injection | current neighbor for R6-RS03 | empirical/mechanistic result; not used as a theorem claim beyond stated decomposition |
| `peng2025implicitadversariality` | arXiv:2510.09181, Peng et al., submitted 2025-10-10 | low-rank bias aligns new-task gradients with sharp old-loss directions through forward/backward propagation | adversarial neighbor for R6-RS03 | reinforces crowded mechanism; no novelty inference |
| `qiao2026selectioncollapse` | arXiv:2606.13732, Qiao et al., submitted 2026-06-11 | biased fragmented-reference selection accelerates recursive collapse and yields power-law diversity decay; Wasserstein proxy mitigation | direct collision killing R6-RS04 | recent preprint; identity verified at arXiv only, so venue is not asserted |
| `gui2024activetta` | ICLR 2024 proceedings PDF plus arXiv:2404.05094/DBLP, Gui, Li & Ji | limited labeled test instances in active TTA; learning-theory guarantee and algorithm | interface collision for R6-RS05 | title/authors/year agree across proceedings, arXiv and DBLP |
| `schirmer2025monitoringtta` | NeurIPS 2025 proceedings, Schirmer, Jazbec, Naesseth & Nalisnick; arXiv:2507.08721 | sequential risk monitoring for an adapting TTA model without test labels | second occupied bridge for R6-RS05 | proceedings and arXiv identities agree |
| `dalili2025multiteachermerging` | arXiv:2512.21288, Dalili & Mahdavi, submitted 2025-12-24 | scarce-unlabeled multi-teacher KL calibration; PAC-Bayes/heterogeneity excess-risk framing | direct neighbor killing R6-RS06 | preprint identity verified; no ICLR acceptance claimed |
| `wu2026stablelora` | arXiv:2603.05204, Wu, Gao, Li & Wu, submitted 2026-03-05 | self-stability conditions for LoRA feature learning and weight-shrinkage intervention | current collision for R6-RS07 | preprint only; title says “Langauge” typo in abstract, retained bibliographic title is source title |
| unverified intervention-aware SAE lead | current intervention-aware sparse-autoencoder search result located in 2026 search | appears to optimize intervention behavior rather than reconstruction alone | nondecisive current-neighbor context for R6-RS08 | metadata insufficient for a trusted BibTeX entry; not used for a decisive unique theorem claim |

## Existing global-ledger anchors reused without duplication

- `dayi25a`: LoRA between lazy and feature-learning regimes.
- `feng2025verification`, `yi2025verification`: positive and long-run-limited
  verifier-guided synthetic retraining.
- `di2026bestofmajority`: minimax pass-at-k strategy; prevents reopening G02.
- Continual-learning NTK overlap, deep-linear/two-layer forgetting sources;
  conformal shift/informativeness sources; performative randomization/bandit
  sources; neural-operator discretization sources in the global bibliography.

## Verification exceptions

- The two decisive R6-P01 manuscripts are 2026 arXiv records; no journal DOI is
  implied.  Their arXiv-issued DataCite DOIs verify identity, not peer review.
- OpenReview occasionally exposed challenge pages, so conference status was
  asserted only when the searchable OpenReview record or proceedings record
  directly supplied it.
- The intervention-aware SAE item remains a search-log lead and is deliberately omitted from the
  global BibTeX because author/title metadata was not independently verified.
