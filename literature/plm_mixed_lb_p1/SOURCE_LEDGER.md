# PLM-MIXED-LB-P1 Source Ledger

Audit date: `2026-08-14` (Asia/Shanghai). All theorem claims below were checked
against primary full text. Search non-hits carry no novelty credit.

## Controlling sources

| ID | Primary source and exact result | Native interface and loss | Exact P1 use | SHA-256 of retained PDF |
|---|---|---|---|---|
| P1-S1 | Gu, Yin, Cai, Fan (2026), arXiv:2606.06368v1, Appendix A.1 and Theorem A.1 | `2n` tuples; two public, class-tailored nuisance classes; four upper budgets; expected absolute coefficient risk | Defines the frozen minimax object. Its upper specializes to `n^{-1/2}+rho^2`; its stated lower is smaller on the mixed face. | `AAE23C43852FD85CA2CBCDF218B36844A2FFAB1819F187E16A0DA62F875B99AD` |
| P1-S2 | Gu (2026), arXiv:2607.21541v1, Cor. 2.2, Prop. 2.3, Cor. 3.2 | One shared stochastic class/radius for the matching lower; two-learner TAME for the forward upper | Prop. 2.3 cannot set outcome stochastic budget to zero while retaining the same sparse stochastic outcome class. Cor. 3.2 supplies an order-`rho^2` upper on the frozen face. | `82D53DBB082D831FC89377EF26E1D84A5AC6DDBEB782D2CA4DCB58E21756A446` |
| P1-S3 | Jin--Syrgkanis (2026), arXiv:2512.17341v2, Theorems 6.1 and 7.5 | Anchored nuisance neighborhoods, quantile minimax risk; Theorem 7.5 targets an ECC numerator under a PLM restriction | Establishes a close product-radius lower mechanism, but neither theorem has the public fit-able `H_n` interface or the frozen expected-absolute coefficient minimax quantifiers. | `0C7328D1C7D8CB462CB6ED05D3C347C3209244D4BC90D45EC5366FF07FA9197C` |
| P1-S4 | Jin--Mackey--Syrgkanis (2025), arXiv:2507.02275v3 / NeurIPS 2025, Theorem 3.1 | Binary-treatment PLM coefficient around fixed nuisance estimates, anchored `L2` radii, quantile error | Closest construction and mechanism ancestor. It does not grant the learner the frozen public classes or certify their critical-radius budgets. | `3B458299F3437117AD59412AABD675EF47CEFF47AD8627028CEAAA616D181247` |
| P1-S5 | Balakrishnan--Kennedy--Wasserman (2023/2025), arXiv:2305.04116v2, Theorems 1--2 | Fixed pilots, quadratic/ECC functionals, squared risk | Foundational fuzzy-hypothesis and product-error ancestor; target, loss and access differ. | `57BE5566AE48FA193771C7E0F9DC586617D95D5213BEC94316755CB90559C400` |
| P1-S6 | Gu (2025), COLT open-problem note, PMLR 291 | Historical PLM bracket, squared-error presentation | Motivation and backward lineage only; Appendix A.1 of P1-S1 controls the frozen theorem. | `72A96E3352B728F6696F00260082097C441B4CD012327DBAA022E207BCE17E0B` |

## Version and metadata audit

- P1-S1 remains arXiv `v1`, submitted 2026-06-04.
- P1-S2 remains arXiv `v1`, submitted 2026-07-23.
- P1-S3 is controlled by arXiv `v2`, dated 2026-01-05.
- P1-S4 is controlled by arXiv `v3`, dated 2025-11-07; the official
  NeurIPS 2025 proceedings record was also verified.
- P1-S5 is controlled by arXiv `v2`, dated 2025-06-07.

The existing bibliography already contains the six records. No bibliography
change is needed: an arXiv record for P1-S4 remains bibliographically valid
even though its official proceedings record was separately verified.

## Source-definition caveat

Equation (3.1) in P1-S1 is printed as a ratio for positive localization
radius, so literal substitution of the singleton/zero-stochastic coordinate
produces `0/0`. The same source declares budgets in `[0,1]^2`, states Theorem
3.1 on that closed domain, and explicitly discusses `m(n,(delta,0))` in
Remark 3.1. P1 therefore uses the only coherent source convention: at
stochastic budget zero, the localized ratio is read by the `r>0` condition
or continuous extension. This convention is disclosed rather than hidden.

## Evidentiary boundary

P1-S3--P1-S5 make the latent-sign/fuzzy mechanism non-new at the level of
proof architecture. What they do not supply is a theorem-level map from their
anchored neighborhoods to one pair of public, learner-fit-able finite classes
whose separate approximation/stochastic coordinates satisfy the source's
`H_n` quantifiers. Whether that interface bridge is material is decided in the
reduction audit; absence of an identical title or formula is irrelevant.

