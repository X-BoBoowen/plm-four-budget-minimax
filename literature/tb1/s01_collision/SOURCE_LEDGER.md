# TB1-S01-C0 Source Ledger

**Cutoff:** sources visible on `2026-08-11`.  Primary full text controls every
theorem judgment.  Search snippets and citation APIs are discovery evidence
only.

| ID | Primary source / verified identity | Version inspected | Role and exact retained fact | Status |
|---|---|---|---|---|
| C0-S01 | [Li, Rakhlin, Jadbabaie, *Convergence of Adam Under Relaxed Assumptions*](https://proceedings.neurips.cc/paper_files/paper/2023/hash/a3cc50126338b175e56bb3cad134db0b-Abstract-Conference.html) | Official NeurIPS 2023 final; arXiv `2304.13972v3`; DOI `10.52202/075280-2272` | Assumptions 1--3, Algorithm 1, Theorem 4.1, Lemma 5.1, Appendix D.3--D.4 and E. Source theorem and dependency map. | Mandatory; controlling source. |
| C0-S02 | [Hong, Lin, *On Convergence of Adam for Stochastic Optimization under Relaxed Assumptions*](https://proceedings.neurips.cc/paper_files/paper/2024/hash/14bb27f680bee45d83bc769738e7f9b5-Abstract-Conference.html) | NeurIPS 2024 final; arXiv `2402.03982v2`; DOI `10.52202/079017-0346` | Eq. (8) and Theorem 4.1 use local `(L0,Lq)` smoothness with `q in [0,2)`, affine sub-Gaussian noise, and a different full-correction Adam parameterization. | Mandatory; adjacent, no `q=2`. |
| C0-S03 | [Zhang, Zhou, Zou, *Convergence Guarantees for RMSProp and Adam in Generalized-smooth Non-convex Optimization with Affine Noise Variance*](https://arxiv.org/abs/2404.01436) | arXiv `2404.01436v3`; TMLR 2025 text | Assumption 3, Algorithm 1, Theorem 4: coordinatewise `(L0,L1)` condition, affine coordinate noise, no bias correction, positive `v0`, expected stationarity. | Mandatory; adjacent. |
| C0-S04 | [Xie, Mohamadi, Li, *Adam Exploits ell-infinity-geometry of Loss Landscape via Coordinate-wise Adaptivity*](https://proceedings.iclr.cc/paper_files/paper/2025/hash/1700ad4e6252e8f2955909f96367b34d-Abstract-Conference.html) | ICLR 2025 final, OpenReview `PUnD86UEK5`; arXiv `2410.08198` | Definition of norm smoothness; Theorems 3.2, 3.5/3.11. Global `ell_infinity` geometry, bounded coordinate noise, and mainly SignGD/RMSProp/blockwise Adam. | Mandatory; adjacent. |
| C0-S05 | [Oikonomidis, Quan, Laude, Patrinos, *Nonlinearly Preconditioned Gradient Methods under Generalized Smoothness*](https://proceedings.mlr.press/v267/oikonomidis25a.html) | arXiv `2502.08532v2`; ICML 2025 | Assumption 3.1 and Theorem 3.2 concern anisotropic relative smoothness and a memoryless nonlinear preconditioner; Example 1.6 matches only Adam with both decay rates zero. | Mandatory; adjacent. |
| C0-S06 | [Yang, Tripp, Sun, Zou, Zhou, *Adaptive Gradient Normalization and Independent Sampling for (Stochastic) Generalized-Smooth Optimization*](https://arxiv.org/abs/2410.14054) | arXiv `2410.14054v4`; TMLR July 2025 | Assumption 1 has exponent `alpha in [0,1]`; algorithms are AN-GD and two-sample IAN-SGD, not Adam. | Mandatory; adjacent. |
| C0-S07 | [Vaswani, Sun, Babanezhad, *Convergence of Steepest Descent and Adam under Non-Uniform Smoothness*](https://arxiv.org/abs/2605.30648) | arXiv `2605.30648v1`; 2026 current text | Assumptions 1--3 and Theorem 4 use nonnegative objectives, Hessian growth in the function value, global Łojasiewicz geometry, and deterministic Adam. | Mandatory; adjacent, not a frozen-class inclusion. |
| C0-S08 | [Li, Qian, Tian, Rakhlin, Jadbabaie, *Convex and Non-convex Optimization Under Generalized Smoothness*](https://proceedings.neurips.cc/paper_files/paper/2023/hash/7e8bb8d17bb1cb24dfe972a2f8ff2500-Abstract-Conference.html) | Official NeurIPS 2023 final; arXiv `2306.01264`; DOI `10.52202/075280-1749` | Definition 3 matches the polynomial Hessian-growth class. Theorems 5.2--5.3 require subquadratic `ell`; Theorem 5.4 is the exact `rho=2` GD lower bound. | Mandatory critical-GD source; adjacent optimizer. |
| C0-S09 | [Wang, Zhang, Meng, Sun, Ma, Chen, *On the Convergence of Adam under Non-uniform Smoothness: Separability from SGDM and Beyond*](https://arxiv.org/abs/2403.15146) | arXiv `2403.15146v2` | Uses `(L0,L1)` geometry and a scalar second-moment Adam modification; does not cover operator-norm `rho=2` source Adam. | Forward-citation lead; adjacent. |
| C0-S10 | [Wang et al., *Provable Adaptivity of Adam under Non-uniform Smoothness*](https://arxiv.org/abs/2208.09900) | arXiv `2208.09900v2`; KDD 2024, DOI `10.1145/3637528.3671718` | RR-Adam on a finite sum, componentwise `(L0,L1)` smoothness, without-replacement sampling, diminishing epoch learning rate. | Backward/forward lineage; adjacent. |
| C0-S11 | [Zhang, He, Sra, Jadbabaie, *Why Gradient Clipping Accelerates Training: A Theoretical Justification for Adaptivity*](https://arxiv.org/abs/1905.11881) | arXiv full text / ICLR 2020 lineage | Definition 1 introduces global Hessian `(L0,L1)` smoothness and analyzes GD/clipped methods, not Adam or `rho=2`. | Backward definition ancestor. |

## Metadata correction

**Append-only correction record:** `2026-08-11T13:16:10.6946566+08:00`.  At the time
of recording, C0 query results and primary-source metadata had been observed;
the semantic terminal had also been identified.  The mandatory-source prompt
abbreviated C0-S06 as “Tripp, Sun, Zou, Zhou.”  The latest arXiv/TMLR lineage
gives the ordered authors as **Yufeng Yang, Erin E. Tripp, Yifan Sun, Shaofeng
Zou, Yi Zhou**.  The source title was correct; the author list was not.  This
is a bibliographic correction only: it adds no query, budget, source slot, or
scientific evidence and changes no comparison rule, gate, or terminal.

## Citation and verification endpoints

- Crossref confirmed C0-S01, C0-S02, and C0-S08 DOI/title/author records.
- arXiv Atom metadata confirmed the latest visible versions for C0-S01--S03
  and C0-S05--S07.
- Semantic Scholar citation pagination returned 124 citing records for
  `ARXIV:2304.13972`; relevant optimizer/smoothness leads were routed to full
  text. OpenAlex and some Semantic Scholar summary calls returned `429` and
  were recorded as failed evidence, not silently replaced.
- DBLP/search metadata were not allowed to override official proceedings or
  latest arXiv author order. In particular, official NeurIPS/Crossref order
  controls C0-S01.

## Evidence boundary

The ledger supports source semantics, theorem comparison, and the statement
that no direct/equivalent theorem was verified within the frozen search.  It
does **not** establish novelty, openness, theorem truth, proof feasibility, or
paper value.
