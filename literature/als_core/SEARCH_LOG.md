# ALS-CORE-K0 freshness and collision search log

**Search date:** 2026-08-10  
**Cutoff:** public material retrievable through the execution date  
**Rule:** primary technical sources only support technical conclusions; search-result non-hit gives no novelty credit.

## Search sequence before protocol freeze

1. Opened and downloaded the COLT 2026 PMLR open-problem page/PDF.
2. Opened and downloaded the NeurIPS 2025 proceedings paper, supplementary archive, code, appendix, and author slides.
3. Reconstructed Algorithm 1, Theorems 2.1/2.2, Appendix D's schedule distinction, and the supplied requirements/code.
4. Downloaded and inspected TensorLy 0.9.0's official wheel to resolve initialization, update, solve, normalization, and stopping defaults.
5. Queried exact title, exact author triplet, `sequential ALS`, `subquadratic`, `r log r`, `random tensor`, `smoothed tensor`, `overparameterized CP`, and combinations restricted to arXiv, PMLR, NeurIPS/OpenReview, and author pages.
6. Queried the cited/ancestor families: Wang et al. gradient dynamics; Sharan--Valiant Orthogonalized ALS; Ge--Ma random landscape; orthogonal tensor power; CP-ALS local convergence/swamps/stationary behavior; random Khatri--Rao least singular values; smoothed tensor decomposition.
7. Queried 2025--2026 forward/concurrent work and exact follow-ups to the COLT open problem.

## Query/result ledger

| Query family | Closest retrieved primary result | Collision result |
|---|---|---|
| exact COLT title and authors | COLT 2026 open problem; NeurIPS 2025 source paper | open, not resolved |
| sequential/vanilla ALS + random tensor + subquadratic | source supplement's TensorLy experiments | empirical only |
| overparameterized tensor factorization | Wang et al. 2020 gradient method | different algorithm |
| orthogonal tensor + ALS | Sharan--Valiant 2017 Orthogonalized ALS | algorithm modified |
| random overcomplete tensor landscape | Ge--Ma 2017 | fourth-order gradient-ascent landscape |
| CP-ALS convergence | Uschmajew 2012 local convergence; Tang et al. 2025 good-initialization theory | no random-init global threshold |
| random Khatri--Rao singular values | Rudelson 2011; later embedding results; ASV 2025's tailored anticoncentration | matrix ingredient only |
| orthogonal tensor decomposition | robust tensor power/deflation literature | forbidden algorithm substitution |
| author pages/slides/current work | ASV slides restating the parallel/sequential gap | no follow-up theorem found |
| 2026 ALS tensor arXiv/OpenReview | no same-object theorem located | bounded non-hit only |

## Exact fatal-collision test

No retrieved public theorem establishes, for standard sequential vanilla CP-ALS on the same independent-random/smoothed third-order model from random initialization, any of:

- global convergence at `k=o(r^2)`;
- a matching `Theta(r log r)` transition;
- a stable random-instance lower-bound obstruction below such a threshold.

**Gate disposition:** `PASS TO FREEZE — NO DIRECT COLLISION LOCATED`.

## Limitations

- Citation indexes and search engines can omit very recent manuscripts.
- The COLT item was recent at the cutoff.
- The absence of a found result is not proof that none exists.
- A post-signal search is required if the kernel produces a structural or certified signal.
