# PLM-4B-CHAR-K2 Source Ledger

## Controlling and closest primary sources

| ID | Source | Exact K2 relation | Direct formula collision? |
|---|---|---|---|
| K2-S1 | Gu, Yin, Cai, Fan, *Optimally taming biases in black-box models for efficient semiparametric estimation*, arXiv:2606.06368v1, Appendix A.1/Theorem A.1 | Defines the exact public-class four-budget minimax experiment; global upper `q+min{a+s^2,D}` and lower `q+AB+M` | no; the two cross terms are absent |
| K2-S2 | Gu, *Optimal use of a black-box learner in semiparametric estimation*, arXiv:2607.21541v1, Theorem 3.1, Corollary 3.2, Proposition 2.3 | Theorem 3.1 supplies the nonasymptotic two-branch upper reduction; Cor. 3.2 displays `min{T_mu,T_pi}` only in the consistency expansion; Prop. 2.3 is a shared-class three-budget lower | upper ancestor, not a matching four-budget lower |
| K2-S3 | Jin and Syrgkanis, *Sharp Structure-Agnostic Lower Bounds for General Linear Functional Estimation*, arXiv:2512.17341v2, Theorems 6.1/7.5 (numbering in retained version) | General fuzzy product-radius lower over anchored nuisance neighborhoods; PLM/ECC specialization | no public `H_n` four-budget reduction |
| K2-S4 | Jin, Mackey, Syrgkanis, *It's Hard to Be Normal: The Impact of Noise on Structure-agnostic Estimation*, arXiv:2507.02275v3 / NeurIPS 2025, Theorem 3.1 | Closest binary-treatment PLM product mechanism around fixed nuisance anchors | no public-class critical-radius theorem |
| K2-S5 | Balakrishnan, Kennedy, Wasserman, *The Fundamental Limits of Structure-Agnostic Functional Estimation*, arXiv:2305.04116v2 | Fuzzy-hypothesis/product-error ancestor for quadratic and ECC functionals | different target, loss, and access |
| K2-S6 | Gu, COLT 2025 open-problem note | Historical PLM rate bracket under squared-error wording | superseded for the frozen risk by K2-S1 |

## Primary links

- https://arxiv.org/abs/2606.06368
- https://arxiv.org/abs/2607.21541
- https://arxiv.org/abs/2512.17341
- https://arxiv.org/abs/2507.02275
- https://arxiv.org/abs/2305.04116

## Retained source integrity

The K2 audit reused the byte-preserved local PDFs already retained for A0/P1.
No bibliography or historical source file was modified. Metadata fields were
cross-checked against official arXiv records; theorem fields were checked in
the full PDFs.

