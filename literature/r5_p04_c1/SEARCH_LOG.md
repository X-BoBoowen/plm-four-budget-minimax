# R5-P04-C1 Cross-Community Search Log

Protocol freeze: `2026-08-11T20:59:51.7672337+08:00`.  
Search performed after freeze on `2026-08-11` (Asia/Shanghai).

## Budget accounting

- Successful new independent primary full texts: **16 / 18**.
- Failed endpoints: **2 / 30**.
- Maximum attempts at any intended source: **2 / 3**.
- Frozen F0 full texts reused as context: **12**; not counted as new C1
  successes.
- Search-result snippets and non-hits: zero novelty evidence.

## Query families executed

1. Frobenius factor regularization / nuclear-norm variational identity.
2. Weighted trace norm under non-uniform sampling and right/left weighting.
3. Trace-norm multi-task learning and representer theorems.
4. Reduced-rank regression and rank-constrained nuclear regression.
5. Convex versus factorized global optimality/projective tensor norms.
6. Nuclear-norm regression zero estimator, KKT, dual spectral threshold.
7. Atomic norms, polar gauges, latent group trace norms.
8. Deep-linear/matrix-factorization explicit and implicit regularization.
9. Nonnegative/simplex-constrained factorization.
10. Bilinear/matrix-estimation phase transitions and symmetry breaking.
11. MoE load balancing, phi-balancing, specialization, collapse, linear and
    cosine routers, population objectives, and 2025--2026 forward work.

## Successful full-text attempts

| ID | Endpoint | Lines/field actually inspected | Result |
|---|---|---|---|
| C1-S01 | [Srebro, Rennie & Jaakkola 2004 PDF](https://proceedings.neurips.cc/paper_files/paper/2004/file/e0688d13958a19e087e123148555e4b4-Paper.pdf) | Lemma 1, factor norms, convex trace norm | success |
| C1-S02 | [Argyriou, Micchelli & Pontil 2009 PDF](https://www.jmlr.org/papers/volume10/argyriou09a/argyriou09a.pdf) | matrix regularizers, multi-task trace norm | success |
| C1-S03 | [Salakhutdinov & Srebro 2010 PDF](https://www.cs.cmu.edu/~rsalakhu/papers/tc.pdf) | Eq. 4 variational identity; weighted trace norm | success |
| C1-S04 | [Haeffele, Young & Vidal 2014 PDF](https://proceedings.mlr.press/v32/haeffele14.pdf) | Def. 2 projective tensor norm; factor/global relation | success |
| C1-S05 | [Zhou & Zhao 2015 PDF](https://proceedings.mlr.press/v37/zhoua15.pdf) | dual, KKT, `lambda_max=||X^T Y||_2` | success |
| C1-S06 | [Vinyes & Obozinski 2017 PDF](https://proceedings.mlr.press/v54/vinyes17a/vinyes17a.pdf) | atomic/gauge definition and polar | success |
| C1-S07 | [Dinuzzo & Fukumizu 2011 PDF](https://proceedings.mlr.press/v20/dinuzzo11/dinuzzo11.pdf) | Lemma 6, rank-constrained nuclear regression, RRR | success |
| C1-S08 | [Bach 2008 PDF](https://www.jmlr.org/papers/volume9/bach08a/bach08a.pdf) | square-loss trace-norm rank consistency | success |
| C1-S09 | [Gunasekar et al. 2017 PDF](https://proceedings.neurips.cc/paper/2017/file/58191d2a914c6dae66371c9dcdc91b41-Paper.pdf) | factorized matrix regression and nuclear implicit bias | success |
| C1-S10 | [Mianjy & Arora 2019 PDF](https://proceedings.mlr.press/v97/mianjy19a/mianjy19a.pdf) | weighted nuclear convex envelope, equalization, global shrinkage | success |
| C1-S11 | [Mairal et al. 2010 PDF](https://www.jmlr.org/papers/volume11/mairal10a/mairal10a.pdf) | NMF/nonnegative constrained factorization | success |
| C1-S12 | [Bai et al. 2024 PDF](https://proceedings.neurips.cc/paper_files/paper/2024/file/5195825ee60d7efc1e42b7f3f3137040-Paper-Conference.pdf) | connectivity, rank/nuclear implicit regimes | success |
| C1-S13 | [Li et al. 2025 PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/17a234c91f746d9625a75cf8a8731ee2-Paper-Conference.pdf) | continual-learning MoE specialization/balance dynamics | success |
| C1-S14 | [Su & Liu 2026 full arXiv text](https://arxiv.org/abs/2601.03577) | posterior balance, entropy, coherence barrier | success |
| C1-S15 | [Nguyen et al. 2025 PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/eee91fc51e026b63f41b026fa5e2b3a0-Paper-Conference.pdf) | cosine-router estimation/specialization rates | success |
| C1-S16 | [Lesieur, Krzakala & Zdeborova 2017/2026 text](https://arxiv.org/abs/1701.00858) | constrained low-rank state evolution and phase diagrams | success |

## Failed endpoints

| Intended source | Attempt | Failure | Budget consequence |
|---|---:|---|---|
| Li et al. ICLR 2025 | abstract-page PDF click | 400/timeout | one failed endpoint; direct canonical PDF succeeded on attempt 2 |
| ICLR 2026 DeLTa workshop paper | OpenReview PDF | anti-bot challenge, no primary body | one failed endpoint; not counted as a source |

No source exceeded three endpoints. Search stopped below both caps after the
decision-relevant lineages were covered.

