# Assumption Ledger

| Item | Appendix A.1 native status | Needed by frozen reduction | Audit |
|---|---|---|---|
| bounded `T,Y,beta,v` | explicit | yes | matched |
| bounded `mu,pi,G` | through `T` and witnesses | yes | implies TAME/SADE regularity `c>=15`, not `c=3` |
| residual variance | `v>=1/3` constant | yes | matched |
| public budgets/classes | explicit | yes | matched |
| public witness `G` | existential/tailored model language | yes | identity of witness must be supplied |
| pointwise-measurable class | not stated | needed for ordinary empirical-process probability | missing |
| standard-Borel parameterization | not stated | needed for general measurable selection | missing |
| exact argmin attainment | not guaranteed | source writes `argmin` | missing |
| measurable approximate ERM | not stated | frozen estimator requires it | missing |
| convexity/closedness/star shape | not stated | not used by HCS bridge; could help selection | may not be added |
| HCS threshold | absent from Appendix budget | TAME requires it | repaired by `s vee h_n` |
| small reference radius | not global | Theorem 3.1 requires | must be partitioned |
| initial-fit consistency | not global | Corollary 3.2 requires | corollary rejected as global route |
| exact `lambda` constant | not supplied | frozen O/R needs | source-package gap |
| branch by realized error | unavailable and forbidden | no | correctly excluded |
| D normalization safety | not guaranteed by full budget cube | frozen D needs | fatal uncovered cell |
| A weight cap `M` | source needs `M>=2c^2` | frozen `M=18` | not certified because Appendix only gives `c>=15` for residuals |
| clipping | target bounded | final scalar only is safe | used |
| computation/oracle | none in minimax statement | none claimed | no efficiency claim |

## Net assessment

The HCS mismatch is repairable without theorem-rate drift. The measurable
selection interface and the absent generic-source proof remain unresolved.
The D normalization/selection issue is a certified failure of the frozen
estimator, not merely a missing assumption.
