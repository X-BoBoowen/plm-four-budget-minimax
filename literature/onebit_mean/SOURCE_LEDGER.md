# ONEBIT-K0 source ledger

All entries are primary sources. `FULL PDF AUDIT` means the locally stored text/PDF was inspected for the native model and decisive theorem/proof fields. `INTERFACE AUDIT` means the primary theorem/abstract and input model were checked because the direct-resolution stop gate made downstream synthesis unnecessary.

| ID | Source/version | Access and decisive location | Audit | Relevance / disposition |
|---|---|---|---|---|
| OB-01 | Lau & Scarlett, COLT 2026, PMLR 336 | https://proceedings.mlr.press/v336/lau26a.html; Open Problem 1, Secs. 1–2 | FULL PDF AUDIT; 6 pp.; SHA `A3B45F5C6AD62B832DD622CDDBA9FFA50999DC2B721397A345F8181C5BDCB01C` | Authority problem and arbitrary-query non-adaptive model. |
| OB-02 | Lau & Scarlett, arXiv:2607.02896v1, 2026-07-03 | https://arxiv.org/abs/2607.02896 | FULL PDF AUDIT; 6 pp.; SHA `EB8CED50FA28B74702811F309A5EC9A894F6AAF32AF4D2E974BC721D3F0C61D8` | ArXiv version of authority source. |
| OB-03 | Lau & Scarlett, arXiv:2604.07796v2, 2026-05-22 | https://arxiv.org/abs/2604.07796; Thms. 5, 9, 11, 16; Cor. 18; Sec. 4.3 | FULL PDF AUDIT; 44 pp.; SHA `32529853AEDF0F507E62C5244EB20328F689AF9B133AF31D7B53BF754B1D5611` | Adaptive optimum, matching all-protocol lower bound, interval-only gap, two-stage upper bound. |
| OB-04 | Lau & Scarlett, arXiv:2509.21940v2 / AISTATS 2026 | https://arxiv.org/abs/2509.21940 | FULL PDF AUDIT; 28 pp.; SHA `88A909F023B68DEF7BC0BE6D51FF0DCF6704FE5CC929136B368B529EDB97A7E0` | Precursor threshold/interval theory; no arbitrary-set resolution. |
| OB-05 | Abdalla & Chen, arXiv:2601.07074v1 | https://arxiv.org/abs/2601.07074 | FULL PDF AUDIT; 35 pp.; SHA `47D8255FB677BCE65C9B3EEA12C12045280F38595571CEA4B84FE30926E68C96` | Dithered one-bit robust mean; extra range/location or unquantized access. |
| OB-06 | Miao, arXiv:2607.24358v1, 2026-07-27 | https://arxiv.org/abs/2607.24358; Def. 1.1; Thm. 2.1; Cor. 4.4; Prop. 5.1; App. D | FULL PDF AUDIT; 22 pp.; SHA `85B285F974B2DEEFC67A6D891BBCAF40608AD81F7721A81FFACE34627D1A5368` | **Direct resolution:** fully non-adaptive public-coin arbitrary Borel queries at adaptive order. |
| OB-07 | Kipnis & Duchi, IEEE TIT 68(9), 2022 | https://arxiv.org/abs/1901.03403 | INTERFACE AUDIT | Symmetric log-concave/parametric efficiency; not the finite-moment class. |
| OB-08 | Cai & Wei, JMLR 25(37), 2024 | https://jmlr.org/papers/v25/21-0316.html | INTERFACE AUDIT | Distributed Gaussian mean; localization/refinement decomposition. |
| OB-09 | Kumar & Vatedka, TMLR 2026 | https://openreview.net/forum?id=g95C4zIEPg | INTERFACE AUDIT | Location–scale family with unknown variance; asymptotic/parametric. |
| OB-10 | Dagan & Feldman, STOC 2020 | https://doi.org/10.1145/3357713.3384315 | INTERFACE AUDIT | Interaction separation for other distributed-learning tasks. |
| OB-11 | Acharya et al., IEEE TIT 68(1), 2022 | https://arxiv.org/abs/2007.10976 | INTERFACE AUDIT | Interactive inference under information constraints. |
| OB-12 | Acharya et al., COLT 2022 | https://proceedings.mlr.press/v178/acharya22b.html | INTERFACE AUDIT | Structured sparse estimation interaction gap; different object. |
| OB-13 | Acharya et al., NeurIPS 2023 | https://proceedings.neurips.cc/paper_files/paper/2023/hash/a07e87ecfa8a651d62257571669b0150-Abstract-Conference.html | INTERFACE AUDIT | Unified high-dimensional interactive lower bounds; different parametric geometry. |
| OB-14 | Duchi & Rogers, COLT 2019 | https://proceedings.mlr.press/v99/duchi19a.html | INTERFACE AUDIT | LDP/communication-complexity lower bounds; extra privacy channel restriction. |
| OB-15 | Braverman et al., STOC 2016 | https://doi.org/10.1145/2897518.2897582 | INTERFACE AUDIT | Distributed SDPI ancestor; no native scalar arbitrary-set separation. |
| OB-16 | Han, Özgür & Weissman, COLT 2018 | https://proceedings.mlr.press/v75/han18a.html | INTERFACE AUDIT | Geometric distributed lower bounds; parametric/high-dimensional line. |
| OB-17 | Barnes, Han & Özgür, JMLR 21(236), 2020 | https://jmlr.org/papers/v21/19-896.html | INTERFACE AUDIT | Fisher-information communication lower bounds; regular parametric line. |

## Direct-resolution status

`DIRECT RESOLUTION FOUND — CLOSE`

No source in OB-07–OB-17 supplies a theorem that defeats or narrows OB-06 in the native `D(2,R,1)` arbitrary-measurable public-coin model. Search non-hit is not used as correctness or novelty evidence; the decisive evidence is the explicit theorem and construction in OB-06.
