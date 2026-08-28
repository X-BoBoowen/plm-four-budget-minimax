# Current-Version Theorem Audit

Audit date: `2026-08-14`.  All version statements below were re-read from the
live primary record after the R1 protocol freeze.

| Source | Current public version | Full-text evidence | Theorem-level finding |
|---|---|---|---|
| Gu--Yin--Cai--Fan, `2606.06368` | v1, 2026-06-04, 25 pages | PDF SHA-256 `AAE23C43852FD85CA2CBCDF218B36844A2FFAB1819F187E16A0DA62F875B99AD` | Theorem 2.1 gives `n^-1/2 + delta_mu^a + (delta_mu^s)^2` in the one-side regime; Theorem 3.1 matches that risk. Appendix A.1 is the inherited four-budget bracket, not the R1 matching oriented lower pair. |
| Gu, TAME, `2607.21541` | v1, 2026-07-23, 30 pages | PDF SHA-256 `82D53DBB082D831FC89377EF26E1D84A5AC6DDBEB782D2CA4DCB58E21756A446` | Theorem 3.1 is branchwise; Corollary 3.2 gives the minimum of two learner-dependent upper remainders. It provides no matching native four-budget lower result. |
| Jin--Syrgkanis, `2512.17341` | v2, 2026-01-05, 117 pages | PDF SHA-256 `0C7328D1C7D8CB462CB6ED05D3C347C3209244D4BC90D45EC5366FF07FA9197C` | Main bounds are parameterized by anchored nuisance errors. The conclusion explicitly lists disentangling approximation and stochastic errors as future work. |
| Jin--Mackey--Syrgkanis, `2507.02275` | v3, 2025-11-07, NeurIPS 2025 | PDF SHA-256 `3B458299F3437117AD59412AABD675EF47CEFF47AD8627028CEAAA616D181247` | Gaussian/non-Gaussian treatment-noise and binary-treatment results do not state `t(a∧t)` and `s(b∧s)` under the M1 public-class experiment. |
| Yu--Mukherjee--Banerjee--Ritov | OpenReview last modified 2026-05-02; AISTATS 2026 Poster | Official forum and attached full-text record `hE0fklpjVk` | Replication-induced functional undersmoothing is analyzed for Nadaraya--Watson and random-feature examples; no four-budget PLM matching theorem. |
| Liu--Mukherjee--Robins, `2606.22391` | v1, 2026-06-21 | live arXiv record and paper | Higher-order estimators asymptotically dominate DML for two other monotone-bias functionals; not the present PLM class-pair law. |
| Balakrishnan--Kennedy--Wasserman, `2305.04116` | v2, 2025-06-07 | live arXiv record and paper | Structure-agnostic black-box lower framework; anchored estimates rather than public approximation/stochastic class budgets. |
| Bonvini--Kennedy--Dukes--Balakrishnan, `2405.08525` | v2, 2024-12-12 | live arXiv record and paper | Smoothness-augmented ATE theory; assumptions and target differ. |
| van der Laan--Luedtke--Carone, `2411.02771` | v2, 2025-06-27 | live arXiv record and paper | Calibrated asymptotic inference; no same-loss matching minimax law. |

## Adversarial conclusion

No public current theorem supplies both oriented terms as minimax necessary
contributions, and no checked theorem becomes the full R1 law by mere
substitution, constant absorption, or elementary algebra.  This statement is
a collision verdict under the frozen definition, not a novelty claim.
