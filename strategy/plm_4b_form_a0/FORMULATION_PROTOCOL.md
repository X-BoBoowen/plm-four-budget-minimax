# PLM-4B-FORM-A0 Formulation Protocol

## Frozen status

- Phase: `PLM-4B-FORM-A0 — NORMALIZED FOUR-BUDGET PARTIAL-LINEAR MINIMAX FORMULATION AUDIT`.
- Freeze time: `2026-08-13T22:22:26.5112820+08:00` (Asia/Shanghai).
- Freeze state: `FROZEN BEFORE GAP DERIVATION, FORK GENERATION, OR SUPPLEMENTAL SEARCH`.
- This file is the controlling protocol. It may not be overwritten. Any correction must be an appended amendment stating the reason, time, and whether any gap derivation, fork result, falsifier result, or supplemental-search result had already been observed.
- This audit creates a new lineage. It is not a revival, correction, or continuation of `B1-OP02`.

## Controlling sources and versions

1. **Controlling scientific source:** Gu, Yin, Cai, and Fan, *Optimally taming biases in black-box models for efficient semiparametric estimation*, arXiv:2606.06368v1, submitted 2026-06-04. The current arXiv PDF and explicit v1 PDF are byte-identical, SHA-256 `AAE23C43852FD85CA2CBCDF218B36844A2FFAB1819F187E16A0DA62F875B99AD`. There is no later version as of freeze.
2. **Mandatory lower-bound comparison:** Jin and Syrgkanis, *Sharp Structure-Agnostic Lower Bounds for General Linear Functional Estimation*, arXiv:2512.17341v2, revised 2026-01-05, SHA-256 `0C7328D1C7D8CB462CB6ED05D3C347C3209244D4BC90D45EC5366FF07FA9197C`. Its v1 PDF, submitted 2025-12-19, is retained at SHA-256 `D4466B87BA0BE6C95784219C39E6F668EB535246D3D2422E79A95B6130A34ABC`.
3. **Motivation only, not experiment control:** Gu, *Open Problem: Structure-Agnostic Minimax Risk for Partial Linear Model*, COLT/PMLR 291 (2025), SHA-256 `72A96E3352B728F6696F00260082097C441B4CD012327DBAA022E207BCE17E0B`.
4. **Framework ancestor:** Balakrishnan, Kennedy, and Wasserman, *The Fundamental Limits of Structure-Agnostic Functional Estimation*, arXiv:2305.04116v2, revised 2025-06-07, SHA-256 `57BE5566AE48FA193771C7E0F9DC586617D95D5213BEC94316755CB90559C400`.

The 2025 note's displayed squared-error experiment is not silently repaired or imported. Appendix A.1 of arXiv:2606.06368v1 is the sole controlling experiment and uses expected absolute error.

## Canonical experiment

The audit must reproduce, without strengthening or weakening, Appendix A.1 equations (3.1), (A.1), and (A.2):

- `2n` i.i.d. observations `(X,T,Y)`; `X` is uniform on `[0,1]^d`.
- `T = pi(X)+u`, `E[u|X]=0`, and `E[u^2|X]=v>=1/3`, where the conditional variance is the same scalar `v`; `Y=T beta+mu(X)+epsilon_Y`, `E[epsilon_Y|X,T]=0`.
- `mu` and `pi` range over bounded function classes; `|beta|`, `|v|`, `|T|`, and `|Y|` are bounded by 3 exactly as in (A.1).
- For each nuisance, the outer adversary chooses a function class in `H_n(delta_bar)`. Membership in `H_n` means existence of a uniformly bounded black-box class with a uniform approximation guarantee and a localized-population-Rademacher critical-radius guarantee.
- The estimator is a function of the `2n` tuples and potential black-box classes `G_mu,G_pi` tailored to the selected nuisance classes. The source explicitly gives the algorithm knowledge of all four budgets for selecting between upper-bound procedures.
- Target: scalar `theta(P)=beta`.
- Loss/risk: `E_{P^{2n}} |hat theta-theta(P)|`; no squared-risk or root-MSE translation.
- Quantifier order: `sup_{F_mu in H_n(delta_mu), F_pi in H_n(delta_pi)} inf_{hat theta} sup_{P in P(F_mu,F_pi)} E|hat theta-theta(P)|`.
- Budget domain: each pair lies in `[0,1]^2`; the four coordinates may depend on `n`, subject to nonempty `H_n` and distribution families.

If the frozen model cannot be made source-exact without inventing a learner input, radius guarantee, distribution restriction, loss convention, or quantifier, the audit terminates at Terminal D.

## Four budgets

- `delta_mu^appr`: uniform outcome-class approximation radius supplied through `H_n`.
- `delta_mu^stoc`: outcome black-box localized-complexity critical-radius upper budget supplied through `H_n`.
- `delta_pi^appr`: uniform treatment-regression-class approximation radius supplied through `H_n`.
- `delta_pi^stoc`: treatment-regression black-box localized-complexity critical-radius upper budget supplied through `H_n`.

These are upper-budget guarantees/radii, not observed realization errors. They are not to be merged into two total nuisance errors and may not be redefined.

## Required bracket reconstruction

The audit will copy every minimum, product, sum, square, `n^{-1/2}` term, budget domain, and hidden constant convention from Theorem A.1 into a common absolute-risk unit. It will then enumerate nonempty budget sequences where the source upper and lower expressions have a diverging ratio after the shared parametric term is controlled. A search non-hit or a merely different display is not a gap.

## Exactly two forks

No third fork may be generated.

1. `FU — sharper estimator`: same canonical experiment and four budgets; candidate theorem may only seek an upper bound matching the published lower envelope.
2. `FL — sharper minimax lower bound`: same canonical experiment and four budgets; candidate theorem may only seek a lower bound matching the published upper envelope.

Each fork receives one exact theorem schema, a full formulation card, a dependency DAG, a constructive falsifier, a collision screen, and sequential fatal-gate evaluation. At most one fork may survive. A fork may not be rescued by changing the loss, access model, nuisance class, conditional-variance condition, or budget definition.

## Dependency labels and single-bridge rule

Every material edge must be labeled exactly one of:

- `PUBLISHED-EXACT`
- `PUBLISHED-WITH-GAP`
- `ELEMENTARY-COMPLETE`
- `NEW-BRIDGE`
- `UNDEFINED`
- `FALSE`

A survivor may have at most one `NEW-BRIDGE`. Every material `PUBLISHED-WITH-GAP` obligation counts as an additional nonstandard breakthrough. Any `UNDEFINED` or `FALSE` material edge kills the fork. After its sole new bridge, all remaining edges must be `PUBLISHED-EXACT` or `ELEMENTARY-COMPLETE`.

## Falsifier-first rule

Before positive route design, each fork must receive its strongest same-experiment attack.

- `FU`: exhibit a legal class pair and two/fuzzy hypotheses whose separation exceeds the candidate upper expression, or show that the proposed data-defined estimator requires information not granted by (A.2).
- `FL`: exhibit a source-backed estimator beating the candidate lower expression in a claimed regime, or show that a proposed hard family cannot realize all four `H_n` budgets and the PLM observation law simultaneously.

Failure to find a falsifier is not positive evidence. A finite family is decisive only with independent certificates for boundedness, nonemptiness, budget membership, observation law, target separation, and testing divergence.

## Sequential fatal gates

The gates are applied in order; first failure terminates that fork, and later gates are recorded as not reached.

1. Canonical experiment is uniquely source-defined.
2. Claimed gap occurs in nonempty legal budget sequences and is not hidden by `n^{-1/2}`.
3. Candidate theorem has exact quantifiers and absolute-risk units.
4. Candidate preserves all four budgets and native learner access.
5. Candidate is not already implied by a mandatory source.
6. Constructive falsifier does not refute the candidate.
7. Dependency DAG has no `UNDEFINED` or `FALSE` material edge.
8. Dependency DAG uses at most one `NEW-BRIDGE` and no extra `PUBLISHED-WITH-GAP` breakthrough.
9. The central bridge is decision-changing and boundedly testable.
10. Targeted primary-source collision screen finds no direct theorem-level resolution.
11. Strongest credible result reaches the ICLR theoretical floor without a second scientific breakthrough or large experiment.
12. The fork dominates closure/null after ignoring sunk cost; at most one fork advances.

## Collision budget

After freeze, inspect at most 12 additional primary full texts, limited to structure-agnostic semiparametric minimax lower bounds, PLM coefficient estimation with black-box nuisances, empirical balancing/calibration estimators, sparse/approximate PLM lower bounds, and current 2025–2026 descendants of the mandatory sources. Search snippets, abstracts, author claims, and citation non-hits confer no novelty credit. A direct same-input/same-loss/same-quantifier/same-four-budget theorem triggers Terminal B.

## Historical non-reopening

`B1-OP02` was parked because the 2025 note did not supply a source-stable loss convention. This audit neither edits that record nor claims it was wrong. Its new controlling object is the later, source-explicit absolute-risk experiment (A.2). The historical result remains closed with zero credit.

## Prohibited drift

No fork may:

- switch to squared error, root-MSE, high-probability loss, or a different sample size;
- add direct nuisance-truth access, pilot estimates, oracle radii beyond the four source budgets, or a new sample;
- delete either nuisance learner or restrict only to the already-solved unlearnable-propensity regime;
- impose smoothness, sparsity, RKHS, parametric, shared-basis, or well-conditioning structure as a theorem assumption;
- redefine, merge, condition on, or retrospectively choose the four budgets;
- generate a third fork, prove a full theorem, execute an experiment, draft a paper, or claim novelty.

## Legal terminal decisions

- **Terminal A:** `ONE PLM-4B SINGLE-BRIDGE FORMULATION SURVIVES — REQUEST PI BOUNDED-KERNEL AUTHORITY`.
- **Terminal B:** `PLM-4B GAP ALREADY RESOLVED OR COLLIDES — CLOSE LINEAGE`.
- **Terminal C:** `PLM-4B FORKS REQUIRE MULTIPLE INDEPENDENT BREAKTHROUGHS — CLOSE WITHOUT CREDIT`.
- **Terminal D:** `PLM-4B CANONICAL EXPERIMENT OR GAP IS NOT WELL-DEFINED — PARK WITHOUT CREDIT`.

No ordinary hold, ranking, automatic kernel authority, proof authority, experiment authority, Idea credit, Program credit, or paper authority is legal.
