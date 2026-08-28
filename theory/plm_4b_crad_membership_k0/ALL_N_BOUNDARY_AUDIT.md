# All-`n` and Boundary Audit

This audit concerns the `c_rad` membership repair only. Registered issues ZR-001 and RN-001 remain open and are not silently repaired.

| Falsifier/boundary | Exact result | Consequence for K0 |
|---|---|---|
| `c_rad downarrow 0` | For `0<c<=23/192`, `lambda=192c/23`; P/O constants scale linearly and M quadratically. | Every fixed positive value works, but no constant is uniform down to zero. |
| `c_rad=0` | All legal difference classes collapse in `L2(P_X)`; at `a=b=0,s=t=1`, a known-nuisance estimator has `O(n^-1/2)` risk while `X=2`. | Written theorem is false at zero even after a favorable positive-radius convention. |
| `c_rad<0` | Positive stochastic budgets require a nonnegative number to be at most a negative one. | Ordinary positive-budget public-pair sets are empty; domain is invalid. |
| `n=1` | P/O/M component sizes are at most one and `q=1`, so each is scalar-dominated by the existing all-`n` splice. The splice public classes have zero positive-radius complexity. | No `c_rad` gap. RN-001 remains a separate target-range defect. |
| `s=0` | P and M are zero; their active dictionaries collapse to `{0}`. | Positive-radius membership is trivial; literal `r=0` remains ZR-001. |
| `t=0` | O and M are zero; their active dictionaries collapse to `{0}`. | Same boundary disposition. |
| arbitrarily small positive `s,t` | If below the nonparametric critical branch, the target component is `<q`; if on the active branch, `N budget^2>=8` regardless of how small the budget is because `n` is correspondingly large. | No hidden lower bound on a positive budget. |
| `a=0` | `O=0`; M and P certificates do not use outcome approximation. | No division or illegal class needed. |
| `b=0` | `P=0`; M and O certificates do not use propensity approximation. | No division or illegal class needed. |
| `a=t` | `O=t^2`; O target gap remains a fixed multiple of `tw`. | Equality is included without a limit argument. |
| `b=s` | `P=s^2`; P target gap remains a fixed multiple of `sw`. | Equality is included without a limit argument. |
| `s=t` | `M=s^2`; both separate normalized constraints use their own denominator. | No “minimum-only” shortcut. |
| dictionary size `p=1` | At zero active budget, `ceil(exp(0))=1`, and the construction explicitly uses the singleton zero class. | No fictitious nonconstant Walsh direction is required on a zero component. |
| ceiling in `log p` | `p<=e^x+1<=2e^x`, `x=64N budget^2`; hence `log(32p^2)<=log128+128N budget^2<129N budget^2` on `N budget^2>=8`. | The ceiling is fully paid; no grid or floating logarithm is called exact. |
| envelope/positivity equality | The original construction has strict margins. P scales every response-side perturbation; O scales its treatment mean/target; M scales both. | `lambda<=1` cannot cross an equality boundary; treatment smaller-side mass stays at least `3v_0/4` before normalization. |
| exact variance | For channel mean `m_x`, masses give `E T=m_x`, `E T^2=v_0+m_x^2`, `Var(T)=v_0`. | Scaling a mean coefficient does not alter the required variance. |
| splice boundary | At `n=16` and `budget^2=q=1/4`, `N budget^2=8`, so the nonparametric entropy proof applies. Strictly below, the component is `<q`. | The two branches are exhaustive and do not overlap ambiguously. |

## All-radius point

The finite-class calculation is global. For every radius the localized class is a subset of the global difference class. Dividing the same global bound by `3r` makes the normalized bound largest at the smallest allowed positive radius. Thus the proof covers the supremum over all radii; it is not a critical-radius-only calculation.

## Dependency boundary

The nonparametric P/O/M pairs are complete legal pairs after fixed-`rho` scaling. On q-dominated cells, K0 verifies only that the scalar public pair's difference classes have zero positive-radius complexity. It deliberately does not fix S-002/RN-001. Therefore the terminal closes Ω-T01/T02, not the full manuscript correctness ledger.

