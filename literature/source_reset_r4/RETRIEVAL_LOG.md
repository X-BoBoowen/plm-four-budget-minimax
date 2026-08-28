# SOURCE-RESET-R4 Retrieval Log

Only a primary PDF or primary full-text HTML from which theorem fields were reconstructed is marked `SUCCESS`. A work is counted once even if multiple successful representations existed.

## Successful independent primary full texts (15)

| ID | Stratum | Work | Successful endpoint | Pages/extent | Counted |
|---|---|---|---|---:|---|
| FT01 | S1 | Huang et al., *A Formal Framework for Understanding Length Generalization in Transformers* | arXiv PDF 2410.02140 | 85 pages | yes |
| FT02 | S1 | Izzo et al., *Quantitative Bounds for Length Generalization in Transformers* | arXiv HTML/PDF 2510.27015 | 48 pages | yes |
| FT03 | S2 | Chen et al., *Sampling is as easy as learning the score* | arXiv PDF 2209.11215 | 29 pages | yes; theorem ancestor |
| FT04 | S2 | Zhang et al., *Minimax Optimality of Score-based Diffusion Models* | arXiv PDF 2402.15602 | 45 pages | yes |
| FT05 | S2 | Wainwright, *Fast Score-Based Sampling via Log-Concave Reductions* | official PMLR PDF | 30 pages | yes |
| FT06 | S3 | Chowdhury et al., *Patch-level Routing in Mixture-of-Experts is Provably Sample-efficient for CNNs* | official PMLR PDF | 41 pages | yes |
| FT07 | S3 | Han and Zhong, *A Theoretical Framework for Auxiliary-Loss-Free Load Balancing...* | arXiv PDF 2512.03915 | 36 pages | yes |
| FT08 | S3 | Chen et al., *phi-Balancing for Mixture-of-Experts Training* | arXiv PDF 2605.15403 | 18 pages | yes |
| FT09 | S4 | Xue et al., *Which Features are Learnt by Contrastive Learning?* | official PMLR PDF | 33 pages | yes |
| FT10 | S4 | Cui et al., *An Augmentation-Aware Theory for Self-Supervised Contrastive Learning* | arXiv PDF 2505.22196 | 19 pages | yes |
| FT11 | S5 | Cao et al., *The Implicit Bias of Batch Normalization...* | official PMLR PDF | 55 pages | yes |
| FT12 | S5 | Schechtman and Schreuder, *The late-stage training dynamics...* | official PMLR PDF | 30 pages | yes |
| FT13 | S5 | Li, Wang, and Yu, *Fast Mixing of SGD with Normalization and Weight Decay* | official NeurIPS PDF | 16 pages | yes; theorem ancestor |
| FT14 | S6 | Chandrasekaran et al., *Efficient Discrepancy Testing for Learning with Distribution Shift* | official NeurIPS PDF | 46 pages | yes |
| FT15 | S6 | Bar, Shaer, and Romano, *Protected Test-Time Adaptation via Online Entropy Matching* | arXiv PDF 2408.07511 | 38 pages | yes |

## Failed endpoint attempts (18/30)

| Failure ID | Work | Endpoint | Failure class | Budget effect |
|---|---|---|---|---|
| FE01 | Huang et al. | arXiv experimental HTML 2410.02140 | 404 | none |
| FE02 | Awasthi et al. | OpenReview PDF QL3J1fyAFv | access challenge | none |
| FE03 | Chen et al. diffusion | arXiv experimental HTML 2209.11215 | fetch/internal error | none |
| FE04 | Zhang et al. | arXiv experimental HTML 2402.15602 | fetch/internal error | none |
| FE05 | Wainwright | raw PMLR PDF through web parser | parser/internal error | none |
| FE06 | Huang et al. | OpenReview PDF U49N5V51rU | access challenge | none |
| FE07 | Han--Zhong | OpenReview PDF sQHZ2w8UzP | HTTP failure | none |
| FE08 | Han--Zhong | OpenReview attachment endpoint | HTTP failure | none |
| FE09 | Chen et al. phi-balancing | OpenReview PDF DZbzIOguz4 | HTTP failure | none |
| FE10 | Chen et al. phi-balancing | OpenReview attachment endpoint | HTTP failure | none |
| FE11 | Cui et al. | OpenReview PDF cN9GkuBo4w | HTTP failure | none |
| FE12 | Cui et al. | OpenReview attachment endpoint | HTTP failure | none |
| FE13 | Han--Zhong | OpenReview forum endpoint | access challenge | none |
| FE14 | Chen et al. phi-balancing | OpenReview forum endpoint | access challenge | none |
| FE15 | Cui et al. | repeated OpenReview PDF parser attempt | HTTP 429 | none |
| FE16 | Li--Wang--Yu | OpenReview PDF qgWJkDiI5p | HTTP failure | none |
| FE17 | Chandrasekaran et al. | OpenReview PDF ojIhvhQBAQ | HTTP failure | none |
| FE18 | Bar et al. | OpenReview PDF qamfjyhPeg | HTTP failure | none |

No paper exceeded three **source classes** (official proceedings, author/alternate host, arXiv/OpenReview). URL variants within one OpenReview source class are reported separately as failed endpoints. No failure was interpreted scientifically.
