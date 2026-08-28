# Phase 3R6 Tournament Source Ledger

## Verification method

Metadata were checked field-by-field against the primary arXiv record/full text and, where available, an official proceedings or journal page. An arXiv-only item is marked `single-primary-record`; this means its title/authors/year/eprint are verified to that record, not that it is peer reviewed. Theorem scope was checked from full text when HTML/PDF text was accessible. No citation count or novelty inference is used.

| Key | Verified identity | Primary location | Second metadata location | Theorem-level role | Status |
|---|---|---|---|---|---|
| `ramani2026optimizerdependence` | Ramani; Jain; 2026; arXiv:2605.29387 | arXiv HTML/full record | HiLD workshop notation in full text | finite-width fitted slopes; informal Proposition 2.1 | verified; workshop |
| `volkova2026robustscalingoptimizers` | Volkova; Safaryan; Lampert; Alistarh; 2026; arXiv:2602.07712 | arXiv HTML/full record | DBLP metadata | shared-exponent fits; GD quadratic Theorem 6.3/C.4 | verified; preprint |
| `amari2021preconditioning` | Amari; Ba; Grosse; Li; Nitanda; Suzuki; Wu; Xu; ICLR 2021; arXiv:2006.10732 first posted 2020 | arXiv full record/PDF | ICLR/DBLP publication metadata | exact asymptotic risk under general preconditioner; RKHS PGD rate comparison | verified; conference; preprint/publication years separated |
| `yang2024preconditionedregression` | Yingzhen Yang; 2024; arXiv:2407.11353 | arXiv full record | — | positive improved minimax exponent for a designed PGD/early-stopping method | single-primary-record |
| `bach2025ztransform` | Francis Bach; 2025; arXiv:2507.03404 | arXiv full record | cited and summarized in Volkova full text | exact asymptotic machinery for fixed quadratic spectral measures | verified; preprint |
| `velikanov2024powerspectral` | Velikanov; Yarotsky; 2024; JMLR 25(81):1–78 | JMLR official page | arXiv/journal metadata | tight upper/lower power-law optimization rates | verified; journal |
| `celisse2020discrepancy` | Celisse; Wahl; 2020; arXiv:2004.08436 | arXiv full text | — | native residual stopping and oracle inequalities for spectral filters | single-primary-record |
| `mei2019randomfeatures` | Mei; Montanari; 2019; arXiv:1908.05355 | arXiv record | later journal lineage | proportional RFRR precise test-error asymptotics | verified |
| `bordelon2021structuredsgd` | Bordelon; Pehlevan; 2021; arXiv:2106.02713 | arXiv record | OpenReview | exact structured-feature SGD learning curves | verified |
| `defilippis2024dimensionfree` | Defilippis; Loureiro; Misiakiewicz; 2024; arXiv:2405.15699 | arXiv full text | NeurIPS 2024 official PDF | deterministic equivalent and sharp power-law excess rates for RFRR | verified; conference |
| `latourelle2023dysonrandomfeatures` | Latourelle-Vigeant; Paquette; 2023 preprint, 2026 journal publication | arXiv:2312.09194 | Random Matrices: Theory and Applications DOI metadata | correlated Dyson equation and RFRR test-error deterministic equivalent | verified; version-year distinction recorded |
| `atanasov2024scalingrenormalization` | Atanasov; Zavatone-Veth; Pehlevan; 2024 preprint | arXiv:2405.00592 | 2026 journal PDF metadata | structured-covariate risk/scaling via free probability | verified; version-year distinction recorded |
| `misiakiewicz2024krrgcv` | Misiakiewicz; Saeed; 2024; arXiv:2403.08938 | arXiv full record | author publication page | deterministic test error and uniform GCV consistency | verified; preprint |
| `knowles2014anisotropic` | Knowles; Yin; 2014; arXiv:1410.3516 | arXiv full text | journal lineage | anisotropic local law for separable sample covariance | verified |
| `fan2026nonseparablelocal` | Fan; Ma; Paquette; Wang; 2026; arXiv:2602.17960 | arXiv record | — | anisotropic local law for non-separable/random-feature covariance | single-primary-record |
| `wortsman2025powerlawkrr` | Wortsman; Loureiro; 2025; arXiv:2510.04780 | arXiv record | — | KRR risk under anisotropic power-law input covariance | single-primary-record |
| `kunstner2025bigram` | Kunstner; Bach; 2025; arXiv:2505.19227 | arXiv/official NeurIPS record | DBLP | optimizer-dependent power laws in a diagonal Zipf bigram model | verified; conference |
| `wen2025fantastic` | Wen; Hall; Ma; Liang; 2025; arXiv:2509.02046 | arXiv full record | — | fair optimizer comparison; scale-decaying speedup | single-primary-record |
| `qiu2025preconditionedtransfer` | Qiu; Chen; Phan; Lei; Wilson; 2025; arXiv:2512.05620 | NeurIPS 2025 official page/PDF | arXiv | width/depth hyperparameter transfer and persistent preconditioner gains | verified; conference |
| `bahri2021explainingscaling` | Bahri; Dyer; Kaplan; Lee; Sharma; 2021 preprint/2024 PNAS | project bibliography and PNAS page | DOI metadata | fixed-optimizer random-feature scaling ancestor | previously verified |
| `maloney2022solvablescaling` | Maloney; Roberts; Sully; 2022; arXiv:2210.16859 | arXiv | — | solvable neural scaling model | previously verified |
| `bordelon2024dynamicalscaling` | Bordelon; Atanasov; Pehlevan; ICML 2024 | PMLR official page | project bibliography | finite-time neural scaling dynamics | previously verified |

## Metadata conflict notes

1. `amari2021preconditioning`: arXiv:2006.10732 was first posted in 2020 and the paper was published at ICLR 2021. The bibliography uses the publication year and records the earlier preprint year in a note.
2. `latourelle2023dysonrandomfeatures`: the arXiv submission year is 2023; the journal publication date is 2026. The bibliography keys the preprint year and records the later publication in a note, avoiding a false year merge.
3. `atanasov2024scalingrenormalization`: the arXiv version is 2024 and a journal PDF appears in 2026. The key uses the preprint year and records no false 2024 volume/page data.
4. `bahri2021explainingscaling`: the project key follows the 2021 preprint while the PNAS article is later; this pre-existing convention is not silently rewritten in this Tournament.

## Critical theorem and section loci

These are the loci actually used in the Tournament, not a claim that every proof in the cited work was independently rechecked.

### Critical citation identities

| Title | Authors | Year | Venue/status | Stable primary link |
|---|---|---:|---|---|
| *On the Optimizer Dependence of Neural Scaling Laws* | Vansh Ramani; Shourya Vir Jain | 2026 | arXiv preprint; manuscript states acceptance at HiLD @ ICML 2026 | [arXiv:2605.29387](https://arxiv.org/abs/2605.29387) |
| *Towards Robust Scaling Laws for Optimizers* | Alexandra Volkova; Mher Safaryan; Christoph H. Lampert; Dan Alistarh | 2026 | arXiv preprint | [arXiv:2602.07712](https://arxiv.org/abs/2602.07712) |
| *When Does Preconditioning Help or Hurt Generalization?* | Shun-ichi Amari; Jimmy Ba; Roger Grosse; Xuechen Li; Atsushi Nitanda; Taiji Suzuki; Denny Wu; Ji Xu | 2021 | ICLR 2021; preprint first posted 2020 | [arXiv:2006.10732](https://arxiv.org/abs/2006.10732) |
| *Dimension-Free Deterministic Equivalents and Scaling Laws for Random Feature Regression* | Leonardo Defilippis; Bruno Loureiro; Theodor Misiakiewicz | 2024 | NeurIPS 2024 | [arXiv:2405.15699](https://arxiv.org/abs/2405.15699) |
| *Dyson Equation for Correlated Linearizations and Test Error of Random Features Regression* | Hugo Latourelle-Vigeant; Elliot Paquette | 2023/2026 | arXiv preprint 2023; journal publication in *Random Matrices: Theory and Applications* in 2026 | [arXiv:2312.09194](https://arxiv.org/abs/2312.09194) |
| *A Non-Asymptotic Theory of Kernel Ridge Regression: Deterministic Equivalents, Test Error, and GCV Estimator* | Theodor Misiakiewicz; Basil Saeed | 2024 | arXiv preprint | [arXiv:2403.08938](https://arxiv.org/abs/2403.08938) |
| *Anisotropic Local Laws for Random Matrices* | Antti Knowles; Jun Yin | 2014 | arXiv preprint; journal lineage | [arXiv:1410.3516](https://arxiv.org/abs/1410.3516) |
| *Anisotropic Local Law for Non-Separable Sample Covariance Matrices* | Zhou Fan; Renyuan Ma; Elliot Paquette; Zhichao Wang | 2026 | arXiv preprint | [arXiv:2602.17960](https://arxiv.org/abs/2602.17960) |

### Audited loci and project relation

| Source | Exact locus used | Audited implication |
|---|---|---|
| Ramani--Jain, arXiv:2605.29387 | Sec. 2.3, Prop. 2.1; Appendix D; Appendix G | the spectral statement is labelled informal; Full NG uses a direct Cholesky solve while iterative methods use a fixed budget; fitted slopes are finite-window evidence |
| Volkova et al., arXiv:2602.07712 | Eq. (7); Sec. 6, Thm. 6.3; Appendix C, Thms. C.2 and C.4 | scalar weighted spectral measure and fixed-quadratic GD yield the stated power/exponential optimization phases |
| Amari et al., ICLR 2021 / arXiv:2006.10732 | Sec. 3, Thms. 1 and 3; Sec. 4, Prop. 5 and Thm. 8; proofs in Appendices D.2, D.4 and D.9 | general-preconditioner asymptotic risk and a positive RKHS preconditioned-rate result already occupy the positive-result lineage |
| Defilippis--Loureiro--Misiakiewicz, NeurIPS 2024 / arXiv:2405.15699 | Thm. 3.3; Sec. 4 scaling-law analysis | deterministic-equivalent test risk and sharp random-feature power-law regimes are existing downstream machinery |
| Latourelle-Vigeant--Paquette, arXiv:2312.09194 / journal 2026 | Eq. (22); Thm. 2.4 | correlated Dyson-equation linearization yields a random-feature test-error deterministic equivalent at fixed spectral parameters |
| Misiakiewicz--Saeed, arXiv:2403.08938 | main deterministic-approximation theorem and the GCV-consistency theorem in the GCV section | native risk-curve estimation exists, but does not itself identify the proposed bimeasure edge law |
| Knowles--Yin, arXiv:1410.3516 | main anisotropic local-law theorem for sample covariance matrices | arbitrary-direction resolvent control is an established method family, so noncommutativity alone cannot carry novelty |
| Fan--Ma--Paquette--Wang, arXiv:2602.17960 | main anisotropic local-law theorem for non-separable sample covariance | current local-law machinery approaches the proposed bridge but does not, in the inspected statement, provide its growing-filter hard-edge quantifiers |

## Source-use boundary

The ledger verifies bibliographic identity and the listed theorem fields. It does not certify proof correctness or novelty. Secondary discovery pages and search snippets are excluded from the collision verdict whenever primary full text was available.
