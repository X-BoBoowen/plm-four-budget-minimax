# P Membership Certificate

Status: `CERTIFIED FOR EVERY FIXED c_rad>0` within the frozen K0 scope.

Fix the strict interior, set `v_0=v_-`,

`m=m_rho=min{1/64,v_0/(4B_0),(B_0-sqrt(v_0))/4}`,

`c=c_rad>0`, `lambda=min{1,192c/23}`, `w=b∧s`, `N=2n`.

On the nonparametric branch `n>=16`, `s^2>=q=n^{-1/2}`, `sw>0`, keep

`p=ceil(exp(64Ns^2))`, `eta=mw/4`,

and replace

`gamma_0=s/256` by `gamma=lambda s/256`,

`Delta_0=2eta gamma_0/v_0` by `Delta=2eta gamma/v_0=lambda Delta_0`,

`kappa_0=gamma_0+Delta_0 eta` by `kappa=gamma+Delta eta=lambda kappa_0`.

The treatment truth amplitudes `±eta` and the unit Walsh carriers are unchanged. Only the outcome-side public/truth coefficients are scaled.

| Field | Original value | Proposed `c_rad`-dependent value | Required inequality | Exact proof |
|---|---|---|---|---|
| 1. Walsh amplitude | `phi_j in {±1}` | unchanged | unit `L2` norm and orthogonality | Multiplying coefficients does not alter the Walsh carrier or Gram orthogonality. |
| 2. Nuisance truth amplitude | propensity `eta=mw/4`; outcomes `gamma_0,kappa_0` | propensity `eta`; outcomes `gamma=lambda gamma_0`, `kappa=lambda kappa_0` | legal PLM truths | `Delta=lambda Delta_0` gives `kappa=gamma+Delta eta=lambda(gamma_0+Delta_0 eta)`. |
| 3. Public-class amplitude | `G_pi={0}`; maximum outcome coefficient `kappa_0` | `G_pi={0}`; maximum outcome coefficient `kappa=lambda kappa_0` | finite public pair before latent index | Publish `{z gamma,z kappa:j<=p,sigma=±1}`; `lambda` uses only fixed `rho`. |
| 4. Dictionary size `p` | `ceil exp(64Ns^2)` | unchanged | enough mixture entropy | Scaling reduces likelihood perturbations, so no smaller entropy is needed. A dyadic cube with `2^d-1>=p` supplies `p` nonconstant characters. |
| 5. `log p` | `log(32p^2)<=129Ns^2=258ns^2` | unchanged | include ceiling | `p<=exp(x)+1<=2exp(x)`, `x=64Ns^2`; hence `log(32p^2)<=log128+128Ns^2<129Ns^2` because `Ns^2>=8` and `log128<8`. |
| 6. Localized Rademacher complexity | `<46 kappa_0 s<=23s^2/64` | `<46 kappa s<=23lambda s^2/64` | global bound dominates every localized subclass | Cardinality `<=16p^2`, envelope `2kappa`, and Massart; every localized supremum is no larger than the global one. |
| 7. Normalized all-radius ratio | `<=23s/192` | `<=23lambda s/192` | `<=cs` for every `r>=s,r>0` | Divide the global bound by `3r>=3s`; `lambda<=192c/23`. |
| 8. Approximation budget | propensity distance `eta`; outcome error `0` | unchanged | `eta<=b`, outcome `0<=a` | `eta=mw/4<=w<=b`; both outcome truths are listed in `G_mu`. |
| 9. Target separation | `Delta_0=m sw/(512v_0)` | `Delta=lambda m sw/(512v_0)` | fixed positive multiple of `P=sw` | Substitute `eta=mw/4`, `gamma=lambda s/256` into `2eta gamma/v_0`. |
| 10. Exact residual variance | treatment channel variance `v_0` at means `±eta` | unchanged | exactly `v_0` under both labels | Three-point masses use the unchanged means `±eta`; their second moment is `v_0+eta^2`. |
| 11. Boundedness/positivity | strict at `lambda=1` | strict | all six atom factors positive and envelopes legal | Every response predictor involving `gamma,kappa,Delta` is multiplied by `lambda<=1`; treatment masses are unchanged. The original strict margins therefore remain. |
| 12. Common reference | `Delta_0(v_0+eta^2)=eta(kappa_0+gamma_0)` | `Delta(v_0+eta^2)=eta(kappa+gamma)` | label sign averages agree atomwise | Both sides are multiplied by `lambda`; equivalently use `Delta v_0=2eta gamma` and `kappa=gamma+Delta eta`. |
| 13. Gram energy | `K_0<=s^2/225`, `K_1<=s^2/196` | same upper bounds | likelihood Gram controlled | Terms `gamma,kappa,Delta` shrink; the unscaled `eta` term is already covered. Triangle bounds decrease and the common-reference denominator margin weakly improves. |
| 14. chi-square/TV | `chi^2<=exp(-(64-1/196)Ns^2)<e^-511`; cross TV `<1/2` | same upper bounds | fixed testing distance | `p` is unchanged and both `K_l` retain their old upper bounds. |
| 15. Le Cam expected-loss | `Delta_0/8` | `Delta/8` | expected absolute loss `>=lambda m P/(4096v_0)` | Apply the same expected-loss testing lemma to the unchanged TV threshold. |
| 16. Small-budget branch | if `s^2<q`, `P<=q` | unchanged | no gap in component order | `sw<=s^2<q`; the singleton scalar splice has zero public-class complexity for every positive radius. Its separate target-range defect RN-001 remains outside K0. |
| 17. Small-`n` branch | if `n<16`, `P<=1<=4q` | unchanged | cover `n=1,...,15` | Budgets lie in `[0,1]`; the scalar splice again has zero difference-class complexity. |
| 18. All-`n` splice | nonparametric at `n>=16,s^2>=q`; scalar otherwise | unchanged | exhaustive, equality assigned once | At `n=16,s^2=q`, `Ns^2=8` and the finite certificate applies; strict complement uses the scalar dominance. K0 certifies the `c_rad` membership of both branches, not RN-001. |
| 19. Zero-budget boundary | `s=0` or `b=0` gives `P=0` | unchanged | component lower is zero | Use the singleton zero public pair for every positive radius; the literal `r=0` syntax is ZR-001 and is not repaired here. |
| 20. Final constant | `min{m/(4096v_0),c_q/4}` | `c_{P,rho}^{(c)}=min{lambda m/(4096v_0),c_q/4}` | positive and budget/`n` independent | `m>0`, `lambda>0` for fixed positive `c`; the scalar term is a separately registered dependency. |

## P conclusion

The P nonparametric public pair belongs to the exact positive-`c_rad` model at every radius and retains rate `s(b∧s)` with a fixed positive loss in constant only. No dictionary exponent, budget exponent, public information, or minimax quantifier changes.

The all-`n` statement here adjudicates Ω-T01/T02 only. It does not certify or repair RN-001/S-002 in the pre-existing scalar splice; consequently Candidate-C1-R1 remains mathematically contested even though the P `c_rad` obligation closes.

