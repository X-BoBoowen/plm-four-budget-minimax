# Phase 1R8 Search Log

**Status:** `FROZEN AT PASS-1 BARRIER`  
**Sampling frame:** `R8-DSF-v1`, SHA-256
`129397E110B8A50AD205D8AE83D6D709F141EA8654186197EF2FBF513E41DB67`  
**Search window:** 2025-01-01 through 2026-08-09, with registered backward
ancestors outside that window  
**Access date:** 2026-08-09  
**Observation rule:** only the queries frozen in `DOMAIN_SAMPLING_FRAME.md`
were issued. Opening links, PDFs, appendices, and cited primary ancestors from
those results did not create a new query batch.

## 1. Query-batch record

| Domain | Batch | Frozen route | Result used only for source triage |
|---|---|---|---|
| R8-D01 | Q1 | current F1 | Returned 2025 exact-convergence and 2025 correlated-participation works. |
| R8-D01 | Q2 | current F2 | Returned participation-bias/debiasing and arbitrary-participation work. |
| R8-D01 | Q3 | backward ancestor | Returned the 2022 unified arbitrary-participation analysis. |
| R8-D01 | Q4 | official current venue | Confirmed the NeurIPS 2025 and ICLR 2025 primary versions. |
| R8-D02 | Q1 | current F1 | Returned an ICLR-2026-under-review bit-efficient condensation manuscript. |
| R8-D02 | Q2 | current F2 | Returned one-shot distillation and synthetic-data/privacy records. |
| R8-D02 | Q3 | backward ancestor | Returned the 2023 theoretical-study workshop record and the 2023 bilevel method. |
| R8-D02 | Q4 | official current venue | No additional admissible full-text lead; non-hit gives zero inference. |
| R8-D03 | Q1 | current F1 | Returned 2024 finite-sample Bayesian discovery and 2025 causal-order work. |
| R8-D03 | Q2 | current F2 | Returned adaptive/budgeted intervention-design records. |
| R8-D03 | Q3 | backward ancestor | Returned 2023 adaptivity-complexity and optimal-intervention ancestors. |
| R8-D03 | Q4 | official current venue | Confirmed ICLR, NeurIPS, PMLR, and arXiv primary versions. |
| R8-D04 | Q1 | current F1 | Returned 2025 pre-calibration and training-dynamics records. |
| R8-D04 | Q2 | current F2 | Returned the provable GPFQ ancestor and reliability records. |
| R8-D04 | Q3 | backward ancestor | Confirmed the 2022/2023 provable-PTQ paper and older calibration practice. |
| R8-D04 | Q4 | official current venue | No additional accessible theorem-level calibration-risk source. |

All 16 registered batches were used. No fifth batch, reformulated query,
replacement domain, or cross-domain transfer was used.

## 2. Full-text opening order

An item counts only when substantive primary HTML/PDF text was opened.
Challenge pages, abstracts, snippets, and venue metadata do not count.

### R8-D01

1. `R8-D01-S01` — Ying, Li and Yang (NeurIPS 2025), 46-page PDF.
2. `R8-D01-S02` — Wang and Ji (NeurIPS 2022), 14-page PDF.
3. `R8-D01-S03` — Sun et al. (ICLR 2025), 32-page PDF.

The L4DC 2025 participation-control PDF returned an access error; its abstract
was not used as evidence and it is not counted.

### R8-D02

1. `R8-D02-S01` — *Toward Bit-Efficient Dataset Condensation* (ICLR 2026
   under review), 19-page anonymous PDF.
2. `R8-D02-S02` — an ICLR 2025 synthetic-data privacy paper, 18-page PDF;
   rejected as outside the declared downstream-training target.
3. `R8-D02-S03` — Feng, Vedantam and Kempe, *Embarassingly Simple Dataset
   Distillation*, 23-page arXiv PDF.

The Izzo–Zou workshop abstract was accessible, but the primary PDF was blocked
by an OpenReview challenge. It is evidence-insufficient and not counted.

### R8-D03

1. `R8-D03-S01` — Zhou, Elahi and Kocaoglu (NeurIPS 2024), 27-page PDF.
2. `R8-D03-S02` — Aglietti et al., active optimal-intervention design,
   substantive primary article text.
3. `R8-D03-S03` — Choo, Shiragur and Uhler (AISTATS 2024), 26-page PDF.
4. `R8-D03-S04` — Chevalley, Schwab and Mehrjou (ICLR 2025), 26-page PDF.
5. `R8-D03-S05` — Choo and Shiragur, adaptivity complexity, 23-page arXiv PDF.

### R8-D04

1. `R8-D04-S01` — Zhang, Zhou and Saab, provable GPFQ, 36-page arXiv PDF.
2. `R8-D04-S02` — Ghaffari et al., statistical pre-calibration, substantive
   primary arXiv text.

Two OpenReview PDF endpoints returned challenge pages. They were not counted
and supplied no exact evidence.

## 3. Exact budget accounting

| Domain | Query families | Batches used/cap | Full texts opened/cap | Leads admitted/cap | Pass-2 Card rule |
|---|---:|---:|---:|---:|---|
| R8-D01 | 2/2 | 4/4 | 3/8 | 2/3 | S01 and S03 |
| R8-D02 | 2/2 | 4/4 | 3/8 | 2/3 | S01 and S03 |
| R8-D03 | 2/2 | 4/4 | 5/8 | 2/3 | S01 and S03 |
| R8-D04 | 2/2 | 4/4 | 2/8 | 1/3 | S01 only |
| **Total** | **8/8** | **16/16** | **13/32** | **7/12** | **7 cards maximum** |

Unused full-text and lead capacity is extinguished. It cannot be transferred
or used after this barrier.

## 4. Non-evidence and stop record

- Search non-hits were not interpreted as novelty, falsity, or impossibility.
- Inaccessible OpenReview/PDF records received no source credit.
- Explicit open/future-work language, where logged, receives `ZERO CREDIT`.
- Source prestige, novelty language, and apparent proof convenience did not
  determine admission.
- Search stopped after every domain completed Q4; no domain hit a reason to
  expand its query family.

After the Pass-1 hash is logged, all literature lookup, link opening, source
addition, and bibliographic supplementation for Phase 1R8 are prohibited.
