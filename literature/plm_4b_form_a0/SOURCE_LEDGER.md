# PLM-4B-FORM-A0 Source Ledger

Audit date: `2026-08-13` (Asia/Shanghai). Only primary full texts count. Search-result non-hits confer no novelty credit.

## Mandatory authorities

| ID | Primary source and version | Date/status | PDF SHA-256 | Theorem-level use |
|---|---|---|---|---|
| M1 | Gu, Yin, Cai, Fan, *Optimally taming biases in black-box models for efficient semiparametric estimation*, arXiv:2606.06368v1 | submitted 2026-06-04; current is still v1 | `AAE23C43852FD85CA2CBCDF218B36844A2FFAB1819F187E16A0DA62F875B99AD` | Controlling Appendix A.1 absolute-risk four-budget experiment and bracket; Theorems 2.1/3.1 supply one-sided upper/lower |
| M2 | Jin, Syrgkanis, *Sharp Structure-Agnostic Lower Bounds for General Linear Functional Estimation*, arXiv:2512.17341v2 | v1 2025-12-19; v2 2026-01-05 | v2 `0C7328D1C7D8CB462CB6ED05D3C347C3209244D4BC90D45EC5366FF07FA9197C`; v1 `D4466B87BA0BE6C95784219C39E6F668EB535246D3D2422E79A95B6130A34ABC` | Theorems 6.1/6.2 general anchored-radius lower principles; Theorem 7.5 PLM expected-conditional-covariance lower; explicitly leaves approximation/stochastic disentangling open |
| M3 | Gu, *Open Problem: Structure-Agnostic Minimax Risk for Partial Linear Model*, PMLR 291 (2025) | COLT 2025, pp. 6220--6224 | `72A96E3352B728F6696F00260082097C441B4CD012327DBAA022E207BCE17E0B` | Motivation and historical bracket only; Eq. (8) squared-error display is not controlling |
| M4 | Balakrishnan, Kennedy, Wasserman, *The Fundamental Limits of Structure-Agnostic Functional Estimation*, arXiv:2305.04116v2 | v1 2023-05-06; v2 2025-06-07; to appear in Statistical Science | `57BE5566AE48FA193771C7E0F9DC586617D95D5213BEC94316755CB90559C400` | Theorems 1/2: squared-risk pilot/anchored structure-agnostic lower and matching first-order upper for quadratic/ECC functionals; different experiment and loss |

### Version-change audit

- `2606.06368`: no update exists; explicit current and v1 downloads are byte-identical. No theorem-change comparison is triggered.
- `2512.17341`: v2 changes the title from “General Functional” to “General Linear Functional,” grows from 95 to 117 pages, and is the controlling mandatory comparison. No four-separate-budget PLM-coefficient theorem appears.
- `2305.04116`: v2 is controlling and records the Statistical Science status.

## Supplemental primary full texts

Five of the frozen maximum twelve were inspected.

| ID | Primary source/version | PDF SHA-256 | Exact relevant result | Collision disposition |
|---|---|---|---|---|
| S1 | Gu, *Optimal use of a black-box learner in semiparametric estimation*, arXiv:2607.21541v1, 2026-07-23 | `82D53DBB082D831FC89377EF26E1D84A5AC6DDBEB782D2CA4DCB58E21756A446` | Cor. 2.2 and Prop. 2.3 match `q+ab+r^2` for one shared class/radius. Cor. 3.2 gives two-learner TAME upper `q+min{a(b+t)+(a+s)^2,b(a+s)+(b+t)^2}+o(q)` under joint consistency. | Most dangerous near-collision. Closes pure-stochastic asymmetry and mirror unlearnable boundary, but not mixed `a t`/`s b` faces or the full A.1 minimax quantifier. |
| S2 | Jin, Mackey, Syrgkanis, *It's Hard to Be Normal: The Impact of Noise on Structure-agnostic Estimation*, arXiv:2507.02275v3 / NeurIPS 2025 | `3B458299F3437117AD59412AABD675EF47CEFF47AD8627028CEAAA616D181247` | Thm. 3.1 binary-treatment anchored nuisance-error lower; Thm. 3.2 Gaussian-noise barrier; higher-order ACE under non-Gaussian treatment. | Different anchored estimate/radius interface and noise subclasses; no four approximation/stochastic budgets. |
| S3 | Liu, Mukherjee, Robins, *On the Asymptotic Inadmissibility of Double Machine Learning Estimators Under Structure-Agnostic Models*, arXiv:2606.22391v1 | `ECA77324100D6724B19C7C2CB1946ABAE822140460C3863BABCDAC6B2AC0240F` | Asymptotic inadmissibility/HOIF dominance for monotone-bias quadratic functionals; ECC is treated separately and not dominated. | Squared MSE, anchored pilots, different functionals; no PLM four-budget rate. |
| S4 | Bonvini, Kennedy, Dukes, Balakrishnan, *Doubly-robust inference and optimality in structure-agnostic models with smoothness*, arXiv:2405.08525v2 | `8B3209C89FD5CEEE49A714BA52D6F0CDB2EA85C17E2552477037404097225D73` | Prop. 2 lower bounds and later estimator guarantees for ATE in hybrid structure-agnostic-plus-smoothness classes. | Adds smoothness/generated-regressor conditions and studies ATE; forbidden assumption for FU/FL. |
| S5 | van der Laan, Luedtke, Carone, *Doubly robust inference via calibration*, arXiv:2411.02771v2 | `B9AE8B991E476C5160F9B199DC73DACB0AFB1CDDEB120917F8A3FD3695AB7A67` | Thms. 2/3: calibrated-DML asymptotic linearity/normality under empirical calibration, projection, and rate conditions. | Inference theorem, not native four-budget minimax; requires first-stage/calibration properties not implied by `H_n`. |

## Full-text handling

All nine controlling/supplemental PDFs are retained in `literature/plm_4b_form_a0/sources/`. Appendix A.1 pages 19--20 of M1 were rendered and visually checked. Source metadata were cross-checked between primary landing pages and PDF title pages; PDF hashes are byte-level SHA-256 values of the retained files.

## Search accounting

The supplemental search used formulation synonyms around structure-agnostic PLM, black-box nuisance minimax, higher-order orthogonality, empirical balancing/calibration, HOIF, two-nuisance lower bounds, and 2025--2026 forward results. Five primary full texts were admitted; seven slots remain unused. No search non-hit is treated as novelty evidence.
