# DIMTRANS-INVEST-A1 publication-grade search log

**Cutoff:** `2026-08-13` (Asia/Shanghai).

**Rule:** search non-hit is not novelty evidence.  A source counts toward the
dangerous-full-text threshold only after its statement/proof and native fields
were inspected, not merely its abstract.

## 1. Longitudinal searches

| Route | Query/action | Result and limitation |
|---|---|---|
| Governing record | exact title, arXiv `2504.14572`, PMLR 291, DBLP | Re-read the complete 32-page primary paper; no post-COLT theorem was added to its mean-estimation section. |
| Open problem | exact title and PMLR record | Re-read all five pages; Question 1 still asks for fixed `F(d,n)` in the inspected version.  This is historical relevance, not a current-open certificate. |
| Exact-title forward web | exact title plus `cited by`, `2026`, `fixed dimension`, `mean estimation` | Located *Undersmoothing Black-Box Models for Functional Estimation* (2026), which cites the paper but studies functional estimation and contains no fixed-dimensional repeated-support theorem. |
| Author succession | current Google Research record; Amir Yehudayoff homepage/CRIS; Shay Moran DBLP; searches for Steve Hanneke and Alexander Shlimovich | No same-object successor was listed.  Author-page incompleteness prevents an absence claim. |
| Slides/notes | exact title plus `slides`, `workshop`, `talk`, `notes`, `filetype:pdf` | Located mirrors and the primary article, but no theorem-bearing successor slides or notes. |
| Exact formulas | `F(d,n) data selection`, `F(n,n)`, `2n/(2n-1)`, exact K0 fractions and two-level masses | No indexed same-object theorem.  Exact-formula non-hits receive zero credit. |
| 2025--2026 forward neighbors | COLT/ICML/NeurIPS/ICLR/AISTATS/JMLR/arXiv queries for data selection, mean estimation and equal-weight selectors | Tinarrage 2026 and Barak-Pelleg--Berend 2026 were the dangerous new mathematical neighbors.  Neither cites the governing paper in its inspected full text and neither uses the same finite-population model. |

The OpenAlex and Semantic Scholar endpoints could not be opened through the
current safe-web interface.  A prior project attempt received HTTP 429 from
OpenAlex, Semantic Scholar and Crossref.  Therefore the forward graph is not
certified exhaustive; the missing export lowers priority confidence.

## 2. Horizontal theorem queries

The following synonym families were searched and then traced backward to
primary theorem ancestors:

1. `equal-coefficient approximate Caratheodory`, `k-fold barycenter`,
   `Maurey empirical method`;
2. `regular simplex grid covering`, `probability type lattice`,
   `barycentric grid approximation`;
3. `probability quantization`, `unbiased type rounding`, `shifted type`;
4. `apportionment`, `quota lottery`, `cumulative dependent rounding`;
5. `pivotal sampling`, `finite-population sampling variance`, `cube method`;
6. `dependent rounding`, `swap rounding`, `pipage rounding`;
7. `matrix rounding`, `covariance domination`, `Loewner rounding`;
8. `exact experimental design`, `V-optimal`, `volume sampling`;
9. `Chebyshev quadrature`, `equal-weight cubature`, `kernel quadrature`;
10. `unweighted mean coreset`, `Caratheodory coreset`, `covariance coreset`;
11. `discrepancy approximate Caratheodory`, `Steinitz vector balancing`;
12. `subset selection mean estimator`, `super-teaching`, `known target`.

## 3. Full-text accounting

Twenty-two dangerous primary full texts were theorem-audited.  Twenty-one
have local read copies with immutable hashes inherited from the PLANARSEL
audit; Bomze--Gollowitzer--Yildirim was inspected in its 15-page author
manuscript.  The corpus is intentionally dangerous rather than balanced:

- native data-selection sources: 2;
- 2026 forward/current neighbors: 2;
- equal-coefficient convex geometry/grid/discrepancy: 7;
- sampling/rounding/apportionment: 8;
- quantization/quadrature/coresets: 3.

The exact per-source fields and hashes are in `SOURCE_LEDGER.md`.  Secondary
surveys, web explainers, inaccessible citation records and irrelevant
empirical instance-selection papers were not counted.

## 4. Search terminal

`NO DIRECT COLLISION IN 22 DANGEROUS PRIMARY FULL TEXTS — FORWARD GRAPH
INCOMPLETE — DISTINCTNESS SUPPORTED, PRIORITY NOT CLEARED`.

