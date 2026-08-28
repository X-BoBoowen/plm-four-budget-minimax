# TAME O Interface and Assumption Map

Source audited: Gu et al. (2026), public v1 PDF
`literature/plm_4b_form_a0/sources/gu2026_tame_v1.pdf`, especially Algorithm
1, Theorem 3.1(O), and the O proof mechanism in Section 5.1.

| Field | TAME public v1 | Frozen Q1/M1 K2 | Verdict |
|---|---|---|---|
| O optimization | exact `argmin` over `R^n` | Borel first-within-`tau_n` pivot enumeration | source shorthand cannot define K2 learner |
| normalization | finiteness of unbounded scalar direction is used to infer `P_n(Ta)=1` | both directions proved; exact effective domain | mechanism agrees, K2 interface is complete |
| minimizer existence | source proof invokes lower semicontinuity/coercivity | K2 proves Lipschitz continuity, coercivity, finite infimum, and does not require attainment | K2 closes omitted selector details |
| measurability | no Borel optimizer construction located | ordinary Borel M1 learner | source does not supply this obligation |
| all-zero treatment sample | not separately specified in Algorithm 1 | exact zero fallback and exponential certificate | K2-specific completion |
| initialization denominator | source uses a floor written as `1/(2c)` in Algorithm 1 | frozen floor is exactly `v_-/2` | source denominator must not be substituted |
| tuning | theorem states `lambda asymp (delta_stoc/delta_pi)^2` | exact frozen `K_lambda(bar s/d_pi)^2` | source does not validate the frozen constant |
| class condition | HCS reference class plus membership of `hat mu` | Q1 all-radii package under M1 | related but not identical interface |
| probability | high-probability deviation from influence average | all-`z` tail plus clipped expected `L1` integration | source alone is insufficient |
| fitted denominator | source proof distinguishes an oracle empirical denominator from initialization | K2 expands `D_O`, `hat D_O`, `tilde D_O` explicitly | consistent mechanism, stronger bookkeeping |
| exact generic proof | Theorem 3.1 is stated; the located Section 5.1 proof is for the specialized theorem and uses exact minimization | independent Q1/M1 proof | no theorem import |
| outer probability | no outer-probability optimizer solution located | not used | no measurability shortcut |

The closest source mechanism is therefore normalization by an unbounded
scalar adversary plus local weight editing.  It does not certify the frozen
M1 estimator or the expected-risk target.  This is an interface audit, not a
novelty claim and not a broad literature search.

