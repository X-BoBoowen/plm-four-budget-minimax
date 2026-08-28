# Inherited Lower Transfer Audit

Status: `QUANTIFIER MATCH TO Q1 VERIFIED; FULL FIELD TRANSFER NOT CERTIFIED
BECAUSE TERMINAL D PRECEDED REPROOF`.

Primary authority: Gu, Yin, Cai, and Fan, arXiv:2606.06368v1, especially
equations (3.1)--(3.3), Proposition 3.1, and Appendix A.1 equations
(A.1)--(A.2), Theorem A.1.  The local PDF hash is
`AAE23C43852FD85CA2CBCDF218B36844A2FFAB1819F187E16A0DA62F875B99AD`.

## Decisive quantifier finding

The source defines its two-learner structure-agnostic risk as a supremum over
legal class pairs, followed by the standard minimax infimum over an estimator
tailored to that pair, followed by a supremum over laws for that pair.  This is
the Q1 order, not Candidate-C0's displayed untagged `inf sup-union` order.

| Field | Gu et al. source | Selected Q1 formulation | Match? | Required argument |
|---|---|---|---|---|
| Sample size | `2n` iid observations | two halves of size `n` | YES | only notation |
| Public class information | estimator may use black-box models tailored to the fixed hard class | estimator is selected after fixed represented pair Gamma | STRUCTURAL YES | identify Gamma with source black-box pair |
| Model-side truths | class `F_mu,F_pi` chosen outside the standard minimax problem | laws for Gamma contain truths satisfying approximation certificates | YES FOR HARD PAIRS | map source F to the Q1 law family |
| Approximation budgets | uniform approximation of source truth class by a black-box class | per-law L2 distance to public class | SOURCE STRONGER ON HARD FAMILY | show every source hard truth meets the candidate certificate |
| Stochastic budgets | all-radii localized complexity of difference classes | same form for `Delta G_mu/pi` | FORM MATCH | track constants and common `P_X` |
| Boundedness | functions/data bounded by 3 in lower experiment | fixed envelope `B0>=3` | YES | no enlargement needed when source hard family used |
| Residual variance | constant and at least `1/3` in source lower experiment | constant `v in [v_-,v_+]` | NOT AUTOMATIC FOR ARBITRARY FROZEN TUPLE | exhibit a source hard family/rescaling inside the exact interval |
| Target/loss | beta, expected absolute error | beta, expected absolute error | YES | none |
| Estimator class | arbitrary data rule tailored to the class pair | per-pair Borel rule | LOWER PRESERVED | lower against a larger rule class implies lower after Borel restriction |
| Proper/improper | unrestricted | unrestricted Borel | YES | none |
| Inf/sup order | `sup_pair inf_rule sup_law` | `sup_Gamma inf_delta_Gamma sup_P` | YES | this is the decisive Q1 match |
| Class-pair quantifier | worst legal pair | worst represented M1 pair | NEEDS EMBEDDING | place each source hard pair in M1 |
| M1 membership | not named; sparse finite-dimensional/bounded hard classes | countable pointwise-dense representation required | PLAUSIBLE, NOT WRITTEN IN SOURCE | use rational coefficients/dictionary indices and dominated convergence |
| Budget boundaries | theorem states all budgets in `[0,1]`, with monotonicity/parametric branches | all budgets in `[0,1]` and all `n>=1` | FORM MATCH | reproduce endpoint mapping rather than cite “same experiment” |

## Transfer verdict

The source resolves the quantifier direction in favor of Q1.  It does not
support Candidate-C0's displayed common untagged estimator.  Under Q1, the
source theorem is a legitimate theorem-level ancestor, but the candidate's
claimed plug-in transfer still needs two written bridges: (i) an exact M1
encoding of the source hard pairs and (ii) residual-variance placement for the
arbitrary fixed `(v_-,v_+)` tuple.  Those bridges were not proved after the
material-formulation terminal triggered.  Therefore the anchored component
receives **no completed transfer credit in this phase**, while its quantifier
order is positively identified.

The TAME source arXiv:2607.21541v1 was also read at its two-learner oracle
theorems and proof context.  It supplies architectural and inequality ancestry
but does not repair the public-input minimax definition and is not substituted
for the Candidate-C0 all-`n`, all-budget, per-M1-pair upper proof.

