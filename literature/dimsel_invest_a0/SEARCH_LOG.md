# DIMSEL-INVEST-A0 search log

**Cutoff:** `2026-08-13` (Asia/Shanghai).  Search non-hits carry no novelty
credit.  Dangerous records were judged only after full theorem/proof
inspection; inaccessible records are marked unresolved.

## 1. Longitudinal route

| Route | Query/action | Result |
|---|---|---|
| Governing source | Exact-title and arXiv/PMLR queries for *Data Selection for ERMs* and the COLT open problem | Primary 32-page paper and 5-page open-problem note reread. |
| Forward index 1 | OpenAlex work/citation API | HTTP 429; no absence inference. |
| Forward index 2 | Semantic Scholar graph API | HTTP 429; no absence inference. |
| Forward index 3 | Crossref work/cited-by API | HTTP 429; no absence inference. |
| General web index | Exact title + `citing`, `fixed dimension`, `equal-weight`, `support reduction`, years 2025--2026 | Located one citing 2026 manuscript, *Undersmoothing Black-Box Models for Functional Estimation*.  Its accessible citation context is unrelated to the fixed-dimensional selector theorem; the full OpenReview attachment returned HTTP 403, so no theorem-level collision judgment relies on it. |
| Author succession | Publication pages/searches for Hanneke, Moran, Shlimovich and Yehudayoff; DBLP/proceedings cross-check | No listed same-object successor was found.  This is incomplete-index evidence, not priority evidence. |
| Exact new certificate | `263/1824`, `2087/1824`, `(3,3,3,3,13)/25`, and `F(4,4)` formulation queries | No relevant indexed hit.  Non-hit gives no novelty credit. |

## 2. Horizontal theorem queries

Two synonym sets were combined with theorem, proof, sharp, covariance and
dimension terms:

1. `equal coefficient approximate Caratheodory`, `k-fold barycenter`,
   `regular simplex grid`, `Maurey empirical method`;
2. `probability type quantization`, `apportionment`, `dependent/pivotal/cube
   sampling`, `matrix rounding`, `covariance domination`, `convex order`,
   `quadrature`, `unweighted mean coreset`.

The closest full texts were then followed backward through their theorem
ancestors and forward through 2025--2026 records.  The high-risk sources were:

- Tinarrage 2026, Theorem 3 (sharp repeated equal-weight barycenters under
  outer unit-ball normalization);
- Bomze--Gollowitzer--Yildirim 2014, Theorem 9 (exact Euclidean covering
  radius of the regular probability grid);
- Chauvet--Ruiz-Gazen 2017, Theorem 1 (pivotal variance domination over
  multinomial sampling);
- Babu--Kumar--Vatedka 2025, Theorems 5.2 and 5.4 (unbiased type mixtures and
  scalar MSE);
- Mirrokni et al. 2017, Theorem 3.4, and Reis--Rothvoss 2022, Theorems 2/4
  (ambient-norm approximate Caratheodory);
- Chevallier 2018, Theorems III.2/III.3 (uniform empirical quantization with
  movable nodes);
- inherited apportionment, balanced-sampling, matrix-rounding, cubature and
  squared-loss coreset full texts recorded in the K0/K1/K2 ledgers.

## 3. Full-text budget

- Inherited primary full texts: 27 unique works across the PLANARSEL and
  DIMSEL-K0 ledgers; they do not consume A0's cap.
- New A0 primary full texts: 1/36, Bomze--Gollowitzer--Yildirim 2014, 15 pages,
  SHA-256
  `C4A04A350FA98FCB5A2C0518374F892E7F8A95D0241F29BE0AC00E8CAA07D36E`.
- Reopened dangerous inherited full texts: governing Hanneke et al.,
  Tinarrage, Mirrokni et al., Reis--Rothvoss, Chauvet--Ruiz-Gazen,
  Chevallier and Combettes--Pokutta.
- Inaccessible forward manuscript: not counted and not used for a collision
  verdict.

## 4. Search terminal

`NO DIRECT THEOREM COLLISION LOCATED — FORWARD COVERAGE INCOMPLETE — NOT
NOVELTY-CLEARED`.

