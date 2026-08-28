# PLM-4B novelty/significance R1 source ledger

Audit date: `2026-08-24` (Asia/Shanghai).  Scope: theorem-level novelty and
paper-floor audit for corrected Candidate-C2.  `SEARCH NON-HIT IS NOT NOVELTY
EVIDENCE` applies throughout.

## Admitted primary sources

| ID | Primary source and version | Full-text evidence used | Candidate-field relevance | Admission and limits |
|---|---|---|---|---|
| S01 | Yihong Gu, *Open Problem: Structure-Agnostic Minimax Risk for Partial Linear Model*, COLT 2025, PMLR 291:6220--6224 | PMLR full PDF, SHA-256 `72A96E3352B728F6696F00260082097C441B4CD012327DBAA022E207BCE17E0B`; formal definition (7)--(9), Theorem 1, and the paragraph immediately after (9) | Native four-budget PLM outer minimax problem and source-exact open question | Admitted as the problem source.  Its loss is expected squared error, its covariate law is uniform, and its residual-variance condition is a lower bound rather than Candidate-C2's fixed-variance field. |
| S02 | Yihong Gu, Qishuo Yin, Tianxi Cai, Jianqing Fan, *Optimally taming biases in black-box models for efficient semiparametric estimation*, arXiv:2606.06368v1, 2026 | Full PDF, SHA-256 `AAE23C43852FD85CA2CBCDF218B36844A2FFAB1819F187E16A0DA62F875B99AD`; Theorem A.1 and definitions (A.1)--(A.2) | Closest lower theorem: expected-L1, bounded PLM, constant variance, known budgets, pair-tailored black-box models | Admitted as the closest theorem.  Its lower rate is exactly the Candidate notation's `q+AB+M`; it does not display `O` or `P`.  Its upper and lower do not match in the full two-learner four-budget setting. |
| S03 | Yihong Gu, *Optimal use of a black-box learner in semiparametric estimation*, arXiv:2607.21541v1, 2026 | Full PDF, SHA-256 `82D53DBB082D831FC89377EF26E1D84A5AC6DDBEB782D2CA4DCB58E21756A446`; Algorithm 1, Theorem 3.1, Corollary 3.2, and Section 2.5 | Direct ancestor of Candidate-C2's editing/calibration upper and two-branch orientation | Admitted.  Corollary 3.2 gives the two-learner upper remainder `min{a(b+t)+(a+s)^2, b(a+s)+(b+t)^2}` up to notation and lower-order terms.  The matching lower in Section 2.5 concerns the one-learner common-stochastic-budget problem, not the four-budget TAME-2 specialization. |
| S04 | Jikai Jin, Vasilis Syrgkanis, *Sharp Structure-Agnostic Lower Bounds for General Linear Functional Estimation*, arXiv:2512.17341v2, 2026 | Full PDF, SHA-256 `0C7328D1C7D8CB462CB6ED05D3C347C3209244D4BC90D45EC5366FF07FA9197C`; overview, Theorem 2.1 route, Sections 6--7 | General aggregate-nuisance product lower bounds and asymmetric sequential perturbation ancestry | Admitted for theorem and method comparison.  It works with aggregate black-box error neighborhoods and general linear functionals; it does not state Candidate-C2's approximation/stochastic four-budget PLM rate. |
| S05 | Jikai Jin, Vasilis Syrgkanis, *A General Structure-Agnostic Lower Bound for Causal Inference*, arXiv:2402.14264 | Full PDF in source archive | Earlier ATE/ATT fuzzy-hypothesis lower-bound lineage | Admitted as an ancestor only; superseded for general comparison by S04. |
| S06 | Jikai Jin, Lester Mackey, Vasilis Syrgkanis, *It's Hard to Be Normal: The Impact of Noise on Structure-Agnostic Estimation*, arXiv:2507.02275 | Full PDF, SHA-256 `3B458299F3437117AD59412AABD675EF47CEFF47AD8627028CEAAA616D181247`; Definitions 2.1--2.3 and Theorems 3.1--3.2 | PLM lower bounds under aggregate nuisance-error access and binary/Gaussian treatment regimes | Admitted.  Different nuisance interface, noise model, loss/quantiles, and no separate approximation/stochastic four-budget theorem. |
| S07 | Sivaraman Balakrishnan, Edward H. Kennedy, Larry Wasserman, *The Fundamental Limits of Structure-Agnostic Functional Estimation*, arXiv:2305.04116 | Full PDF, SHA-256 `57BE5566AE48FA193771C7E0F9DC586617D95D5213BEC94316755CB90559C400`; minimax formalization and fuzzy/product-mixture lower proofs | Framework and lower-bound technology ancestor | Admitted for ancestry.  Its aggregate-neighborhood functionals and rates do not provide Candidate-C2's `O/P` terms. |
| S08 | Peter L. Bartlett, Olivier Bousquet, Shahar Mendelson, *Local Rademacher Complexities*, Annals of Statistics 33(4), 1497--1537, 2005, DOI 10.1214/009053605000000282 | Author full PDF, SHA-256 `43D23EF69350F3B9B42D79D9D123267EE89F6AAE83C813B9880B556F1AD0A787`; Theorem 2.1. Crossref metadata independently confirms title, author order, journal, volume, issue, year and DOI | Empirical-process input used by the upper proof | Admitted as a proof tool only.  It contains neither PLM minimax characterization nor directional nuisance terms. |
| S09 | Victor Chernozhukov et al., *Double/debiased machine learning for treatment and structural parameters*, Econometrics Journal 21(1), 2018, DOI 10.1111/ectj.12097 | Author PDF, SHA-256 `1D51DFFAD897599EA63C6049BB935477C8EDA521FC7A3CC48F00EF4EA86AD00E`; PLR score/rate theorem and nuisance-rate conditions. Crossref/publisher metadata checked | Product-rate/orthogonal-estimation benchmark | Admitted.  Gives asymptotic orthogonal upper results under nuisance-rate assumptions, not the native four-budget outer minimax lower characterization. |
| S10 | Dylan J. Foster, Vasilis Syrgkanis, *Orthogonal Statistical Learning*, Annals of Statistics 51(3), 2023; arXiv:1901.09036 | Full PDF, SHA-256 `1C3CA25BD8A208C75CE2DB090B74271FDD229529031701E64BED14DF22962344`; main orthogonal excess-risk transfer theorems. Crossref metadata checked | General second-order nuisance-error upper principle | Admitted as a general upper ancestor only. |
| S11 | Lin Liu, Rajarshi Mukherjee, James M. Robins, *On the Asymptotic Inadmissibility of Double Machine Learning Estimators Under Structure-Agnostic Models*, arXiv:2606.22391v1, full HTML dated 2026-08-11 | Primary full HTML, Theorem 0 and Sections 1--4 inspected | Current forward result on structure-agnostic DML | Admitted and excluded as a collision: it treats scaled-MSE asymptotic admissibility for quadratic functionals and expected conditional covariance, not the bounded four-budget PLM coefficient risk. |
| S12 | James Robins et al., *Semiparametric Minimax Rates*, Electronic Journal of Statistics 3, 2009 | Primary publisher/Project Euclid full-text record; mixture-vs-mixture testing theorem and examples | Two-fuzzy-hypothesis/product-mixture technology | Admitted as backward theorem ancestry only.  Reusing the testing lemma does not itself determine Candidate-C2's rate or verify membership. |

## Field-verification result

No bibliographic field discrepancy affecting source identity was found for
S01--S12.  S01 was checked against the PMLR record; S02--S07 and S11 against
the versioned arXiv record; S08--S10 against author full text plus DOI/Crossref
or publisher metadata.  The archived PDFs are evidence copies, not additions
to the canonical bibliography.  Per the R1 prohibition, `literature/references.bib`
was not edited.

## Lead exclusions

Search results on robust experimental design for PLMs, partially functional
linear models, sparse additive PLMs, calibration in unrelated prediction
tasks, and optimization-theoretic minimax problems were excluded after their
native observations, targets, and conclusions failed the theorem-field match.
Secondary mirrors, snippets, ResearchGate copies, blogs, and machine-generated
paper summaries were never used for theorem-level conclusions.
