# FKS-OQ2-BRIDGE-K0 Source Ledger

## Load-bearing sources

| ID | Primary source | Exact role in this kernel | Audit status |
|---|---|---|---|
| FKS26 | Feldman, Kamath, Srebro (2026), PMLR 336 | Defines OQ2 and probabilistic relaxations; publicly reports but does not expose a Karchmer--Malach proof flaw. | Full text and relevant formulas checked. |
| KM25 | Karchmer, Malach (2025), PMLR 267/arXiv:2505.10423v1 | Frozen public proof chain: Thms. 3.3/4.1, Lemma A.4, Eqs. (6)--(9), Appendix A.3 boosting. | Both public PDF versions checked. |
| KMS20 | Kamath, Montasser, Srebro (2020), PMLR 125 | Defines probabilistic dimension complexity and the legal shared distribution over embeddings. | Full text checked. |
| F17 | Feldman (2017), PMLR 65 | General randomized SQ/statistical-dimension characterization; prevents conflating SQ characterization with a random-feature representation theorem. | Full text checked. |
| AKMSS21 | Abbe et al. (2021), NeurIPS | Supplies bSGD-to-SQ simulation used upstream of KM25's disputed step. | Main and supplement checked. |
| S08 | Sherstov (2008), *Halfspace Matrices* | Thm. 7.1 connects `sq(A)` to inverse product discrepancy. | Full text checked. |
| FS97 | Freund, Schapire (1997), JCSS | Weak-to-strong boosting with adaptively reweighted example distributions. | Author-hosted full-paper record and theorem interface checked. |
| B94 | Blum et al. (1994), STOC | Classical distribution-specific SQ dimension/SQ lower-bound lineage. | Primary record and the use made in KM25 checked. |
| K98 | Kearns (1998), JACM | General SQ model ancestor. | Primary journal record checked. |
| BES02 | Ben-David et al. (2002), JMLR | Standard Euclidean embedding/dimension-complexity ancestor. | Full text checked. |
| KL24 | Karbasi, Green Larsen (2024), PMLR 237 | Modern source confirming boosting's sequential weak-learner interface; cited by KM25. | Primary PMLR theorem context checked. |

## Admissible source-backed conclusions

1. FKS OQ2 asks for standard universal `dc(H)`, not ADC, and allows randomized adaptive general SQ algorithms.
2. KM25's output is prior-dependent ADC. Even a valid KM25 theorem would not by itself answer FKS OQ2.
3. Sherstov's discrepancy theorem and Abbe et al.'s simulation remain upstream, source-valid dependencies; the audited defect appears after them.
4. Standard boosting accepts a new distribution each round. It cannot alone justify that all resulting weak features were drawn from a single feature-map distribution fixed independently of the target and initial example distribution.
5. FKS26's public notice makes the existence of some flaw public, but not the exact oracle-removal witness, its minimal repair boundary, or the downstream shared-`E` audit.

## Local source paths

All downloaded PDFs are under `literature/fks_sq_bridge/sources/`; their hashes appear in `SOURCE_VERSION_LEDGER.md`. Extracted text and page renders under `tmp/pdfs/` are working aids, not scientific artifacts.

