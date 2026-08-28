# M Membership Certificate

Status: `CERTIFIED FOR EVERY FIXED c_rad>0` within the frozen K0 scope.

Fix `v_0=v_-`, `m=m_rho`, `c=c_rad>0`,

`lambda=min{1,192c/23}`, `w=s∧t`, `N=2n`.

On `n>=16`, `w^2>=q`, `w>0`, keep

`p=ceil(exp(64Nw^2))`

and scale both public stochastic amplitudes:

`gamma_0=mw/4 -> gamma=lambda mw/4`,

`eta_0=w/256 -> eta=lambda w/256`.

Set `Delta=gamma eta/(v_0+gamma^2)`. Both nuisance truths remain in their public classes, so approximation errors stay zero.

| Field | Original value | Proposed `c_rad`-dependent value | Required inequality | Exact proof |
|---|---|---|---|---|
| 1. Walsh amplitude | unit `phi_j` | unchanged | orthonormal finite carriers | Only coefficients are scaled; all Walsh inner products stay exact. |
| 2. Nuisance truth amplitude | propensity `gamma_0`; outcome `eta_0` vs `0` | propensity `gamma=lambda gamma_0`; outcome `eta=lambda eta_0` vs `0` | truths lie in public dictionaries | Each rescaled truth is explicitly listed before the label/index is drawn. |
| 3. Public-class amplitude | `G_pi={z gamma_0}`, `G_mu={0,z eta_0}` | `G_pi={z gamma}`, `G_mu={0,z eta}` | both stochastic budgets simultaneously | The same fixed `lambda` is applied to both sides; no budget-dependent choice beyond the original `w` occurs. |
| 4. Dictionary size `p` | `ceil exp(64Nw^2)` | unchanged | enough entropy for both labels | Scaling lowers both Gram energies, so the existing common dictionary remains conservative. |
| 5. `log p` | `log(32p^2)<129Nw^2=258nw^2` | unchanged | ceiling included | `p<=2exp(64Nw^2)` and `Nw^2>=8`; hence `log(32p^2)<129Nw^2`. |
| 6. Localized Rademacher complexity | outcome `<46eta_0 w`; propensity `<46gamma_0 w` | outcome `<46eta w`; propensity `<46gamma w` | global finite-class bounds for both classes | Outcome cardinality `<8p^2`, propensity cardinality `<=4p^2`; global Massart bounds dominate every localized subset. |
| 7. Normalized all-radius ratio | outcome `<=23w^2/(384s)`; propensity `<=23mw^2/(6t)` | outcome `<=23lambda w^2/(384s)`; propensity `<=23lambda m w^2/(6t)` | outcome `<=cs`, propensity `<=ct` | Use `w<=s,t` and `m<=1/64`; each ratio is `<=23lambda/384` times its budget, hence `<=c/2` times the budget. |
| 8. Approximation budget | both errors zero | unchanged | `0<=a,b` | Both label truths are members of the corresponding rescaled public classes. |
| 9. Target separation | `gamma_0 eta_0/(v_0+gamma_0^2)` | `Delta=gamma eta/(v_0+gamma^2)` | fixed positive multiple of `M=w^2` | `Delta>=lambda^2 m w^2/[1024(v_0+m^2/16)]`. The square loss in `lambda` is fixed in `rho`. |
| 10. Exact residual variance | treatment channel variance `v_0` at mean `z gamma_0` | variance `v_0` at mean `z gamma` | exact under both labels | The rescaled three-point channel has mean `z gamma`, second moment `v_0+gamma^2`, and variance `v_0`. |
| 11. Boundedness/positivity | strict for the original amplitudes | strict | every atom and envelope legal | Both nuisance amplitudes shrink; `Delta<=Delta_0`; all original strict treatment/response margins remain. |
| 12. Common reference | `Delta_0(v_0+gamma_0^2)=gamma_0 eta_0` | `Delta(v_0+gamma^2)=gamma eta` | label sign averages agree atomwise | Identity holds by the definition of the recomputed `Delta`, including the zero atom. |
| 13. Gram energy | `K_0<w^2/9`, `K_1=gamma_0^2/(v_0+gamma_0^2)<w^2/256` | same upper bounds, with exact rescaled `K_1` | both mixture Grams controlled | Every numerator perturbation shrinks; denominator margins improve; `gamma^2/(v_0+gamma^2)` decreases with `gamma`. |
| 14. chi-square/TV | `chi^2<=exp(-(64-1/9)Nw^2)<e^-511`; cross TV `<1/4` | same upper bounds | common-reference testing distance | `p` unchanged and Gram energies do not increase. |
| 15. Le Cam expected-loss | `Delta_0/8` | `Delta/8` | `>=lambda^2 m M/[8192(v_0+m^2/16)]` | Same expected-loss lemma and stronger original TV margin. |
| 16. Small-budget branch | if `w^2<q`, `M<q` | unchanged | scalar dominance | The scalar singleton pair is `c_rad`-legal at positive radii. RN-001 remains inactive and unresolved. |
| 17. Small-`n` branch | if `n<16`, `M<=1<=4q` | unchanged | all `n=1,...,15` | Budget range gives `w<=1`; scalar public difference classes are zero. |
| 18. All-`n` splice | finite M pair at `n>=16,w^2>=q`; scalar otherwise | unchanged | exhaustive and boundary-safe | At equality `Nw^2>=8`, so entropy and TV bounds apply; strict complement is scalar-dominated. |
| 19. Zero-budget boundary | `s=0` or `t=0` gives `w=M=0` | unchanged | zero component | Collapse both rescaled dictionaries to `{0}` for positive-radius checking; do not repair ZR-001. |
| 20. Final constant | `min{m/[8192(v_0+m^2/16)],c_q/4}` | `c_{M,rho}^{(c)}=min{lambda^2 m/[8192(v_0+m^2/16)],c_q/4}` | fixed positive constant | `lambda^2m>0` for every fixed `c>0`; there is no `n` or budget dependence. |

## M conclusion

Both stochastic constraints are independently certified; `w=s∧t` is not used as a substitute for checking the two denominators. The common-stochastic target retains exponent two and loses only the fixed factor `lambda^2`. Thus there is no positive `c_rad` threshold.

The c-rad membership result does not resolve RN-001/S-002 in the separate scalar all-`n` dependency and does not imply proof-complete candidate status.

