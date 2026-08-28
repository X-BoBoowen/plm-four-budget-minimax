# TAME R Expected-Risk Assumption Map

Source audited: frozen local Gu et al. TAME v1 PDF, Algorithm 1, Condition
3.1, Theorem 3.1(R), and Case-2 Proposition 5.4, Lemma 5.5, equations
(5.18)--(5.22).

| Field | TAME v1 | Frozen K1 | Transfer verdict |
|---|---|---|---|
| model | bounded PLM, treatment variance bounded below | bounded Q1/M1 PLM with constant variance in `[v_-,v_+]` | K1 is at least as strong on this field |
| reference class | `G0 in HCS(delta_stoc)` | individual all-radii M1 bound bridged by `bar t` | same localized mechanism after K0 bridge |
| initial estimates | bounded, independent of D1 | D2 M1 approximate LS | compatible; K1 proves its own rates |
| class membership | `hat pi in G0` | `hat pi in G_pi` and `G0=G_pi` | exact R match |
| R edit | exact finite-dimensional argmin | first rational `tau_n` approximate minimizer | K1 carries tolerance; not verbatim source |
| tuning | `lambda asymp(delta_stoc/delta_all)^2` | exact frozen `K_lambda(bar t/d_all)^2` | K1 independently checks constants/rates |
| safe range | `delta_stoc<=1/C`, `1<=z<=n/C` | `bar t<=eta`, `1<=z<=cn` | same type; constants independently frozen |
| denominator | truncated residual square; Case 2 proves inactivity on an event | same floor `v_-/2`, independent certificate | compatible, independently proved |
| tail | high-probability deviation from influence average, plus HCS failure | complete nested all-z tail including edit amplification | K1 is more explicit |
| expected L1 | not the displayed Theorem 3.1 conclusion | layer-cake plus clipping | requires K1's new integration, not automatic transfer |
| same-reference class | Case-2 proof is written for the same `G`; generic Theorem 3.1 permits a separately chosen `G0` containing the easier estimate | R uses `G_pi`; joint outcome fit may use `G_mu` | no same-class assumption added |
| asymptotic statement | Corollary language includes `o(n^-1/2)` regimes | finite-sample expected risk | asymptotic corollary not used |

The source Case-2 proof explicitly produces an edited-vector norm with
`delta_stoc/sqrt(lambda)` and multiplies it by confidence and approximation
terms.  This confirms the ancestry of the dangerous K1 terms but does not
prove their frozen four-budget absorption.  K1 therefore uses TAME only as a
field-level assumption/proof-structure audit, not as a black-box expected-risk
theorem.

No broad literature search was performed.
