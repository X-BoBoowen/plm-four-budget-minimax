# O Membership Certificate

Status: `CERTIFIED FOR EVERY FIXED c_rad>0` within the frozen K0 scope.

Fix `v_0=v_-`, `m=m_rho`, `c=c_rad>0`,

`lambda=min{1,192c/23}`, `w=a∧t`, `N=2n`.

On `n>=16`, `t^2>=q`, `tw>0`, keep

`p=ceil(exp(64Nt^2))`, `eta=w/256`,

and replace the propensity amplitude

`gamma_0=mt/4` by `gamma=lambda mt/4`.

Define `Delta=gamma eta/(v_0+gamma^2)`. The outcome label-zero truth `z eta` is not scaled; the common propensity public class and target shift are recomputed using `gamma`.

| Field | Original value | Proposed `c_rad`-dependent value | Required inequality | Exact proof |
|---|---|---|---|---|
| 1. Walsh amplitude | unit signs `phi_j` | unchanged | unit norm/orthogonality | Scaling only the coefficient `gamma` leaves the Walsh system intact. |
| 2. Nuisance truth amplitude | common propensity `gamma_0`; outcome `eta` vs `0` | common propensity `gamma=lambda gamma_0`; outcome unchanged | legal label truths | Both labels use the same rescaled propensity; outcome approximation mechanism is untouched. |
| 3. Public-class amplitude | `G_mu={0}`, `G_pi={sigma gamma_0 phi_j}` | `G_mu={0}`, `G_pi={sigma gamma phi_j}` | pair public before coordinate/sign/label | `lambda` depends only on fixed `rho`; no realized index is disclosed. |
| 4. Dictionary size `p` | `ceil exp(64Nt^2)` | unchanged | mixture entropy | Smaller likelihood energy makes the original entropy conservative. |
| 5. `log p` | `log(32p^2)<=129Nt^2=258nt^2` | unchanged | ceiling accounted for | With `x=64Nt^2`, `p<=2e^x`; `Nt^2>=8` gives `log(32p^2)<129Nt^2`. |
| 6. Localized Rademacher complexity | `<46gamma_0 t` | `<46gamma t` | all localized radii | The propensity difference class has cardinality `<=4p^2`, envelope `2gamma`; the global Massart bound dominates localization. |
| 7. Normalized all-radius ratio | `<=23t/384` using `m<=1/64` | `<=23lambda t/384` | `<=ct` for every `r>=t,r>0` | `46gamma t/(3r)<=46lambda m t/12<=23lambda t/384<=ct/2`. |
| 8. Approximation budget | outcome error `eta`, propensity error `0` | unchanged | `eta<=a`, propensity exact | `eta=w/256<=a`; both propensity truths lie in the public class. |
| 9. Target separation | `gamma_0 eta/(v_0+gamma_0^2)` | `Delta=gamma eta/(v_0+gamma^2)` | fixed positive multiple of `O=tw` | Since `gamma=lambda mt/4`, `Delta>=lambda m tw/[1024(v_0+m^2/16)]`. |
| 10. Exact residual variance | three-point treatment variance `v_0` at mean `z gamma_0` | variance `v_0` at mean `z gamma` | exact under both labels | The channel formula has second moment `v_0+gamma^2`, hence variance exactly `v_0`. |
| 11. Boundedness/positivity | strict for `gamma_0,eta,Delta_0` | strict | treatment and response atom factors positive | `|gamma|<=|gamma_0|`; `eta` is unchanged; `Delta<=Delta_0` because `x/(v_0+x^2)` is increasing on the construction's range `x<sqrt(v_0)`. All original margins persist. |
| 12. Common reference | `Delta_0(v_0+gamma_0^2)=gamma_0 eta` | `Delta(v_0+gamma^2)=gamma eta` | sign averages coincide | This is the defining identity for the recomputed `Delta`, valid also at the zero treatment atom. |
| 13. Gram energy | `K_0<=t^2/9`, `K_1=gamma_0^2/(v_0+gamma_0^2)<=t^2/256` | same bounds; exact `K_1=gamma^2/(v_0+gamma^2)` | Gram controlled | The `eta` contribution is unchanged and already budgeted; the treatment contribution decreases. `x^2/(v_0+x^2)` is increasing. |
| 14. chi-square/TV | `chi^2<=exp(-(64-1/9)Nt^2)<e^-511`; cross TV `<1/2` | same upper bounds | observation distance fixed | Dictionary unchanged and both Gram energies do not increase. |
| 15. Le Cam expected-loss | `Delta_0/8` | `Delta/8` | `>=lambda m O/[8192(v_0+m^2/16)]` | Combine the target lower bound with the same TV threshold. |
| 16. Small-budget branch | if `t^2<q`, `O<=q` | unchanged | component dominated by scalar order | `tw<=t^2<q`; singleton scalar public classes have zero positive-radius complexity. RN-001 is not repaired. |
| 17. Small-`n` branch | if `n<16`, `O<=1<=4q` | unchanged | cover all small `n` | `t,w<=1`; the scalar splice is `c_rad`-legal because its difference classes are zero. |
| 18. All-`n` splice | finite O pair on `n>=16,t^2>=q`; scalar otherwise | unchanged | no branch gap | Equality is assigned to the finite branch and implies `Nt^2>=8`; strict complement is scalar-dominated. |
| 19. Zero-budget boundary | `a=0` or `t=0` gives `O=0` | unchanged | zero component | Use singleton zero classes at positive radii; ZR-001 remains separately registered. |
| 20. Final constant | `min{m/[8192(v_0+m^2/16)],c_q/4}` | `c_{O,rho}^{(c)}=min{lambda m/[8192(v_0+m^2/16)],c_q/4}` | fixed positive constant | `lambda,m,v_0` are fixed positive quantities; no budget/`n` dependence is introduced. |

## O conclusion

The O construction remains a common-propensity, outcome-deletion experiment. It is not imported from P: its approximation side, common-reference identity, Gram formulas, denominator, and target map have all been recomputed. Its `c_rad` membership holds for every fixed positive `c_rad`, with only a fixed `lambda` loss.

The pre-existing scalar splice remains subject to inactive RN-001/S-002; K0 does not turn this local certificate into proof-complete status for the manuscript.

