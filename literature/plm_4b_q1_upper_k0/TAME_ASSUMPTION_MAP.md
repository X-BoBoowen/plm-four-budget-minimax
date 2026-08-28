# TAME R-Step Assumption Map

Authority: TAME v1, Algorithm 1, Condition 3.1, Theorem 3.1 and the detailed
Case-2 proof, especially Proposition 5.4 and equations (5.10)--(5.22).

| Needed step | Frozen M1 input | TAME input | Equivalent? | Hidden extra structure? | Consequence |
|---|---|---|---|---|---|
| localized multiplier | all-radii `Delta G_pi` bound | `G0 in HCS(delta_stoc)` | yes after `bar t` bridge | no | same relative-plus-radius process |
| critical radius floor | `bar t=C(t vee h_n)` | HCS radius at least `sqrt(log n/n)` | yes | no | controls small radii/base failure |
| D2 `xi f` | bounded centered residual; M1 H | Proposition 5.4 (5.10) | yes | no | comparator moment |
| `m0 f` on both halves | bounded fixed multiplier | (5.11) for `l=1,2` | yes | no | two-sample difference |
| norm equivalence | quadratic contraction | (5.12) | yes | no | `P1 f^2` replacement |
| reference estimate in class | `hat pi in G_pi` | Condition 3.1 requires `hat pi in G0` | yes for R with `G0=G_pi` | no | fitted substitution |
| initial estimates | M1 approximate LS on D2 | bounded estimates independent of D1 | yes, with explicit tolerance | source uses exact argmin notation | M1 is more explicit measurably |
| edited object | Borel `tau` minimizer depending on D2,X1 | exact finite-dimensional argmin | rate-equivalent after tolerance | source suppresses measurability/nonattainment | K0 retains `tau/lambda` |
| sample splitting | independent D1,D2 | explicit in Algorithm 1 | yes | no | nested conditioning |
| R comparator/calibration | objective identity plus uniform events | proofs of (5.18),(5.20) | yes | no product class used | direct ancestry match |
| all-z tail | event built for each `1<=z<=cn` | Theorem 3.1 uses `t in[1,n/C]` plus base HCS failure | K0 is stronger in bookkeeping via `delta_z` | no | no fixed-confidence substitution |
| joint product complexity | not assumed or needed | not assumed in Case 2 | yes | none | individual class complexity suffices |

TAME's source proof confirms that the R comparator and calibration use only
the individual reference-class localized processes.  K0 does not inherit the
source's exact-argmin shorthand; it independently carries M1 Borel
approximation tolerance.  No hidden entropy, star-hull or product-class
condition was found.

