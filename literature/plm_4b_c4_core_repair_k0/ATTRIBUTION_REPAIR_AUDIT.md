# Attribution repair audit

Audit date: 2026-08-26 (Asia/Shanghai).  Only primary full texts were used for
the substantive comparisons.  A search non-hit is not novelty or priority
evidence.  This file recommends future citation changes but does not modify
the canonical bibliography.

## Source ledger

| Source | Primary full text checked | Local audit copy SHA-256 | Role |
|---|---|---|---|
| Balakrishnan, Kennedy, Wasserman, *The Fundamental Limits of Structure-Agnostic Functional Estimation*, arXiv:2305.04116v2 | https://arxiv.org/pdf/2305.04116 | 57BE5566AE48FA193771C7E0F9DC586617D95D5213BEC94316755CB90559C400 | Modern fixed-pilot SA framework; ECC product lower and matching first-order upper. |
| Robins, Tchetgen Tchetgen, Li, van der Vaart, *Semiparametric Minimax Rates*, EJS 3 (2009), DOI 10.1214/09-EJS479 | https://doi.org/10.1214/09-EJS479 | 2304617B3F3DB3DE20080F408C54076ECFDB528E8A38B04EC86F3D8D84B9346F | Two-mixture Hellinger-affinity technique; smoothness-dependent semiparametric examples. |
| Gu, *Open Problem: Structure-Agnostic Minimax Risk for Partial Linear Model*, COLT 2025 | https://proceedings.mlr.press/v291/gu25b.html | 72A96E3352B728F6696F00260082097C441B4CD012327DBAA022E207BCE17E0B | Native four-budget PLM open-problem formulation and Eq. (9) bracket. |
| van der Laan, Luedtke, Carone, *Automatic Doubly Robust Inference for Linear Functionals via Calibrated Debiased Machine Learning*, arXiv:2411.02771v3 | https://arxiv.org/pdf/2411.02771 | EE36F045003D9D1731B9D43803190C2E6FEE0DC737AE1FB0A07E77B4BA17AB24 | Calibrated asymptotic inference when one nuisance is sufficiently good. |
| Liu, Mukherjee, Robins, *On the Asymptotic Inadmissibility of Double Machine Learning Estimators Under Structure-Agnostic Models*, arXiv:2606.22391v1 | https://arxiv.org/pdf/2606.22391 | ECA77324100D6724B19B7C2CB1946ABAE822140460C3863BABCDAC6B2AC0240F | Decision-theoretic inadmissibility/minimax distinction; contextual to SA. |

The failed 1,816-byte PMC response was an anti-automation landing page, not a
source.  The Robins paper was instead verified through the institutional
author repository and DOI metadata.

## Field-level comparisons

### BKW is a necessary foundation citation

BKW Section 3.1 formalizes a second-stage minimax problem around fixed,
independent black-box pilots and declared \(L_2\) neighborhoods.  Theorem 1(3)
gives an expected-conditional-covariance MSE lower of order
\(r_ns_n+1/n\), and Theorem 2 supplies matching first-order performance.
This is the modern structure-agnostic framework ancestor and the correct
baseline for a product nuisance lower.

Candidate-C4 differs materially: the target is a bounded PLM coefficient;
loss is expected \(L_1\); inputs are represented public classes with separate
approximation/stochastic certificates; conditional treatment-residual
variance is constant; and Q1 has an outer class-pair supremum.  BKW does not
give the O/P directional terms.  These differences preserve a residual
contribution, but they do not justify omitting BKW.

Verdict: MUST CITE and compare in the main text and theorem-field table.
Estimated nine-page cost: 3--4 net lines if the current mixed Robins sentence
is replaced rather than appended to.

### Robins et al. (2009) is a technique ancestor, not the SA framework source

Robins et al. Theorem 2.1 controls Hellinger affinity between two mixtures of
product measures.  Its semiparametric examples impose Hölder-type structure;
Theorem 4.1 gives a smoothness-dependent lower rate for an expected
conditional covariance functional.  It is a genuine fuzzy/two-mixture proof
ancestor, but it does not define the modern fixed-pilot or represented-class
structure-agnostic experiment.

The present sentence at Master-R6 lines 389--390 joins “structure-agnostic
functional estimation,” “product lower bounds,” and “fuzzy-testing
methodology” under the sole Robins citation.  That conflates framework
ancestry and technique ancestry.

Verdict: KEEP the BibTeX entry, but split the prose attribution.  Estimated
cost: zero to one net line when combined with the BKW repair.

### Gu (COLT 2025) requires an explicit theorem-field row

Gu fixes \(X\sim\mathrm{Unif}([0,1]^d)\), bounds functions/variables by three,
uses a treatment-residual conditional variance lower bound rather than the
present constant-variance equality, defines approximation and localized
Rademacher budgets, takes an outer supremum over compatible function-class
families, and uses expected squared error.  Its Theorem 1/Eq. (9) brackets the
PLM minimax risk between a lower involving squared stochastic budgets and the
DML product upper; the matching rate is explicitly posed as open.

Candidate-C4's expected-\(L_1\), constant-\(v\), represented M1/Q1 all-\(n\)
field is different.  Nevertheless Gu is the direct problem-formulation
ancestor and should appear in the checked-theorem-fields table, not only in
prose.

Verdict: KEEP the existing entry and citation; add one table row.  Estimated
cost: 2--3 main-text lines.

### Calibrated DML is a required conceptual comparison, not a collision

The current arXiv primary text proves calibrated debiased ML expansions and
asymptotic normality for linear functionals.  Under partial orthogonality, one
nuisance may converge arbitrarily slowly or even inconsistently if the other
is sufficiently good.  This is close to the paper's directional motivation:
performance can depend on which nuisance is well estimated rather than only
on a symmetric product proxy.

It does not provide the bounded finite-sample Q1 minimax law, the four public
budgets, constant treatment-residual variance, expected-\(L_1\) loss, or O/P
necessity.  It is therefore not a theorem-level collision, but omission makes
the directional interpretation look less situated than it is.

Verdict: MUST COMPARE in one compact sentence or table row.  Estimated cost:
2--3 lines.  The existing BibTeX record is stale relative to the checked v3:
its title is shortened and its note identifies v2.  A future bibliography
revision should verify and update title, version/date, and year consistently
against arXiv:2411.02771v3; no change is made in K0.

### Liu--Mukherjee--Robins (2026) is contextual, not mandatory closest work

This paper asks whether minimax DML estimators are asymptotically admissible
inside BKW-style SA neighborhoods.  It produces higher-order dominance for
two monotone-bias examples.  For expected conditional covariance, both the
first- and second-order estimators remain minimax and neither uniformly
asymptotically dominates the other.  It studies MSE/admissibility rather than
the present bounded PLM coefficient four-budget rate.

Verdict: contextual optional citation, not a necessary closest-theorem row.
If included, one line in the broad SA discussion is enough.  Its BibTeX entry
already exists and should not be duplicated.

## Required citation actions for a future correction round

| Entry/action | Recommendation | Net main-text cost |
|---|---|---:|
| balakrishnan2023fundamentalstructureagnostic | Existing canonical entry: cite in prose and add field-comparison row. | +3 to +4 lines |
| robins2009semiparametric | Keep; restrict attribution to two-mixture/fuzzy testing and smoothness-based minimax ancestry. | 0 to +1 line |
| gu2025structureagnosticplm | Keep; add the precise loss/access/variance/quantifier row. | +2 to +3 lines |
| vanderlaan2025calibrateddml | Cite; update stale title/version metadata after separate authorization. | +2 to +3 lines |
| liu2026dmlinadmissibility | Optional contextual citation; no direct-theorem claim. | 0 to +1 line |
| Deletions | None. | 0 |

The total required cost is about 7--11 lines before offsetting cuts.  It can be
kept within the nine-page limit by replacing the current two-line mixed
ancestry sentence and compressing repeated nonclaim prose.  No source supports
a priority claim, and no checked source directly supplies O/P in the repaired
fixed-infinite M1/Q1 theorem field.
