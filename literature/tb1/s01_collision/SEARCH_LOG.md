# TB1-S01-C0 Search Log

**Execution date:** `2026-08-11` (Asia/Shanghai)  
**Protocol:** `strategy/tb1/s01_collision/C0_AUDIT_PROTOCOL.md`  
**Query status:** all 24 frozen queries executed once in the frozen order.  
**Novelty rule:** search non-hit receives zero novelty credit.

## 1. Exact-query execution

| ID | Frozen query | Result disposition |
|---|---|---|
| Q01 | `"Convergence of Adam Under Relaxed Assumptions"` | Located official NeurIPS 2023 source, arXiv lineage, and metadata replicas. |
| Q02 | `"On Convergence of Adam for Stochastic Optimization under Relaxed Assumptions"` | Located arXiv `2402.03982v2` and NeurIPS 2024 final. The theorem keeps `q<2`. |
| Q03 | `"Convergence Guarantees for RMSProp and Adam in Generalized-smooth Non-convex Optimization with Affine Noise Variance"` | Located arXiv `2404.01436v3` / TMLR 2025. Coordinatewise `(L0,L1)` only. |
| Q04 | `"Adam Exploits l_infinity-geometry of Loss Landscape via Coordinate-wise Adaptivity"` | Located ICLR 2025 final. Global norm smoothness, not quadratic gradient-dependent smoothness. |
| Q05 | `"Nonlinearly Preconditioned Gradient Methods under Generalized Smoothness"` | Located arXiv `2502.08532v2` / ICML 2025. Nonlinear memoryless preconditioner; Adam only at `beta1=beta2=0`. |
| Q06 | `"Adaptive Gradient Normalization and Independent Sampling for (Stochastic) Generalized-Smooth Optimization"` | Located arXiv `2410.14054v4` / TMLR 2025. Metadata corrected to five authors led by Yufeng Yang; `alpha<=1`, not Adam. |
| Q07 | `"Convergence of Steepest Descent and Adam under Non-Uniform Smoothness"` | Located arXiv `2605.30648v1` and ICML 2026 listing. Uses function-value curvature plus Łojasiewicz geometry and deterministic Adam. |
| Q08 | `"Convex and Non-convex Optimization Under Generalized Smoothness"` | Identified exact NeurIPS 2023 GD/SGD lineage and Theorem 5.4 as the critical `rho=2` result. |
| Q09 | `Adam "generalized smoothness" "rho=2"` | Returned source and generalized-smooth Adam work, but no same-interface theorem whose text covers the frozen `rho=2` class. |
| Q10 | `Adam "critical exponent" smoothness convergence` | No theorem-level exact critical Adam result located. Hits were broader Adam or generalized-smoothness discussions. |
| Q11 | `Adam "non-uniform smoothness" convergence` | Located KDD 2024 RR-Adam, Wang et al. `2403.15146`, Hong--Lin, and later deterministic work; all differ in exponent/class/algorithm. |
| Q12 | `Adam "gradient-dependent smoothness" convergence` | Located source-local and `(L0,L1)` lineages; no direct `rho=2` theorem. |
| Q13 | `Adam "Hessian growth" convergence` | Located source and curvature-based forward work; no formula-level same-interface inclusion. |
| Q14 | `Adam "(L0,L1)-smoothness"` | Located the linear-growth family, including RR-Adam and later stochastic analyses. Since `rho=1`, these do not cover the full critical class. |
| Q15 | `Adam "(L0,L1,q)-smoothness"` | Located `q<2` Hong--Lin and a 2026 formulation restricted to `q<=1`; neither permits `q=2`. |
| Q16 | `Adam "coordinate-wise generalized smoothness"` | Located Zhang--Zhou--Zou and coordinate-adaptivity work; assumptions/optimizer differ. |
| Q17 | `RMSProp "generalized smoothness" convergence` | Located RMSProp portions of Hong--Lin and Zhang--Zhou--Zou; no source-form Adam critical theorem. |
| Q18 | `"adaptive normalization" "generalized smoothness"` | Located Yang--Tripp--Sun--Zou--Zhou and normalized-gradient work; different optimizer/access. |
| Q19 | `"relaxed smoothness" Adam convergence` | Located source, Hong--Lin, and standard relaxed-smoothness lineages. |
| Q20 | `"rho=2" Adam convergence` | No direct theorem located. The exact `rho=2` hit with a verified theorem was the GD/SGD lower-bound source. |
| Q21 | `"Convergence of Adam Under Relaxed Assumptions" citations` | Located citation-index entrances and forward titles; used only as locators before primary-text comparison. |
| Q22 | `"10.52202/075280-2272" citations` | Located DOI metadata/citation entrances; no terminal inference from snippets. |
| Q23 | `"a3cc50126338b175e56bb3cad134db0b" Adam` | Confirmed the official NeurIPS source identity. |
| Q24 | `"Convergence of Adam Under Relaxed Assumptions" 2025 2026` | Located current citing work, including the 2025--2026 mandatory neighbors; no verified direct collision. |

## 2. Citation/metadata call accounting

The cap of 16 endpoint calls was exhausted; no replacement calls were made.

| Calls | Endpoint and purpose | Status |
|---:|---|---|
| 1--4 | Crossref source DOI, OpenAlex source DOI, Semantic Scholar source record, Crossref Hong--Lin DOI through the browser endpoint | Safe-URL rejection; each attempted call counted. |
| 5 | Crossref source DOI via API | Success: title, ordered authors, 2023, DOI confirmed. |
| 6 | OpenAlex source DOI via API | `429`; counted. |
| 7 | Semantic Scholar source record via API | `429`; counted. |
| 8 | OpenAlex DOI-filter retry with polite pool parameter | `429`; counted; no further OpenAlex retry. |
| 9 | Crossref bibliographic DOI query | Success as a response but unsuitable for forward-citation recovery; no exact reference hits retained. |
| 10 | arXiv batch metadata for six mandatory lineages | Success; latest versions and ordered authors confirmed. |
| 11 | Crossref Hong--Lin DOI | Success: NeurIPS 2024 and DOI `10.52202/079017-0346`. |
| 12 | Crossref exact-title query for the GD/SGD source | Success: DOI `10.52202/075280-1749`, authors, and venue confirmed. |
| 13 | Semantic Scholar citations by source DOI | `404`; counted. |
| 14 | Semantic Scholar citations by arXiv ID, offset 0 | Success: 100 citing records. |
| 15 | Semantic Scholar citations by arXiv ID, offset 100 | Success: remaining 24 citing records. |
| 16 | Semantic Scholar source summary | `429`; counted. |

The two successful citation pages exposed 124 citing records.  Relevant
theorem-level forward leads were then checked against full text or excluded by
their native optimizer/assumption statement.  Citation-index presence is not
treated as novelty or collision evidence.

## 3. Full-text and lead accounting

- **Successful unique paper bodies:** `11`.
- **Failed full-text attempts:** `4` dynamic OpenReview views; official
  proceedings or arXiv exact-version fallbacks were used, but the failed
  attempts still consumed slots.
- **Total full-text attempts:** `15/24`.
- **Mandatory source bodies:** `8/8` successful, all with appendices.
- **Additional bodies:** Wang et al. `2403.15146`, Wang et al. `2208.09900`,
  and Zhang et al. `1905.11881`.
- **Material theorem-matrix rows:** `11/12` maximum (source baseline plus ten
  neighbors). No weak row was added to fill the cap.
- **Proof, probe, counterexample, symbolic, solver, or numerical executions:**
  `0`.

## 4. Stop-rule application

After mandatory-source completion, the source dependency map, and forward /
backward checks, the audit reached a terminal semantic fact: the frozen
Theorem-4.1 admissible-parameter formula is undefined after substituting
`rho=2`.  Remaining work was limited to verifying and documenting that exact
judgment.  No rescue query or replacement Object was introduced.
