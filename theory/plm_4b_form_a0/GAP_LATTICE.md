# Four-Budget Gap Lattice

## Gap measures

Use the source-exact ratio

\[
\Gamma_{A1}=\frac{U_{A1}}{L_{A1}}
\]

and, where `a+s+b+t=o(1)`, the forward-current ratio (suppressing the published `o(q)` term)

\[
\Gamma_{\mathrm{fwd}}=
\frac{q+\min\{A,D,T_\mu,T_\pi\}}{q+AB+M}.
\]

Let `x=x_n=n^{-1/16}` unless a row specifies another sequence. Then `x^k >> q` for every `k<=7`, so the displayed nonparametric ratios are not artifacts of the parametric baseline. Zero stochastic budgets are witnessed by singleton classes; positive stochastic budgets by bounded finite/sparse classes; approximation radii by bounded `L2` thickenings. Small amplitudes plus bounded discrete residuals of constant variance witness nonempty PLM laws.

## Explicit regimes

| ID | Budgets `(a,s;b,t)` | `U_A1` | `U_fwd` | `L_A1` | Ratios and verdict |
|---|---|---:|---:|---:|---|
| G1 pure approximation | `(x,0;x,0)` | `q+x^2` | `q+x^2` | `q+x^2` | both `Theta(1)`; **matching** |
| G2 pure stochastic, equal | `(0,x;0,x)` | `q+x^2` | `q+x^2` | `q+x^2+x^4` | both `Theta(1)`; **matching** |
| G3 all four same order | `(x,x;x,x)` | `q+Theta(x^2)` | same | `q+Theta(x^2)` | both `Theta(1)`; **matching** |
| G4 propensity unlearnable | `(0,x;1,0)` | `q+x^2` | `q+x^2` | `q+x^2` | solved by 2606 SADE; **matching** |
| G5 outcome unlearnable, propensity learnable | `(1,0;0,x)` | `q+x` | `q+x^2` | `q+x^2` | `Gamma_A1~x^-1`, but `Gamma_fwd=Theta(1)`; closed by TAME R-branch |
| G6 outcome exact | `(0,0;x,x)` | `q` | `q` | `q` | **matching** |
| G7 propensity exact | `(x,x;0,0)` | `q` | `q` | `q` | **matching** |
| G8 pure stochastic, outcome harder | `(0,x;0,x^2)` | `q+x^3` | `q+x^4` | `q+x^4+o(x^4)` | A.1 gap `~x^-1`; current **matching** via TAME R-branch |
| G9 pure stochastic, propensity harder | `(0,x^2;0,x)` | `q+x^3` | `q+x^4` | `q+x^4+o(x^4)` | mirror of G8; current **matching** via TAME O-branch |
| G10 approximation-dominated | `(x,x^2;x,x^2)` | `q+Theta(x^2)` | same | `q+Theta(x^2)` | **matching** |
| G11 stochastic-dominated | `(x^2,x;x^2,x)` | `q+Theta(x^2)` | same | `q+Theta(x^2)` | **matching** because `M=x^2` |
| G12 outcome approximation x propensity stochastic | `(x,0;0,x)` | `q+x^2` | `q+x^2` | `q+x^3+o(x^3)` | both ratios `~x^-1`; **real current gap**, controlled by `a t` versus `a t^2` |
| G13 outcome stochastic x propensity approximation | `(0,x;x,0)` | `q+x^2` | `q+x^2` | `q+x^3+o(x^3)` | both ratios `~x^-1`; **real current gap**, controlled by `s b` versus `s^2b` |
| G14 stronger mixed asymmetry | `(x,0;0,x^2)` | `q+x^3` | `q+x^4` | `q+x^5+o(x^5)` | `Gamma_A1~x^-2`, `Gamma_fwd~x^-1`; **real current gap** |
| G15 parametric boundary | `(n^-1/4,0;0,n^-1/4)` | `Theta(q)` | `Theta(q)` | `Theta(q)` | apparent cross gap is hidden below `q`; **no rate gap** |

## Required interpretation checks

### Approximation budgets zero

Rows G2, G8, and G9 cover `a=b=0`. The July 2026 TAME theorem removes the former asymmetric `s t` gap, so no live pure-stochastic fork remains.

### Stochastic budgets zero

Rows G1 and the asymmetric variant `(x,0;x^2,0)` give `U~L~q+x^3`. Pure approximation is already characterized.

### Only one nuisance learnable

- Propensity unlearnable: G4 is the 2606 matching theorem.
- Outcome unlearnable: G5 was not matched in Appendix A.1 but is matched by the July 2026 TAME mirror branch.
- A nuisance exactly supplied: G6--G7 collapse to the parametric rate.

### Same and different nuisance speeds

Same stochastic speed (G2) matches. Different pure stochastic speeds (G8--G9) are now matched. Different *sources* of error (G12--G14), rather than merely different total nuisance speeds, generate the surviving gap.

### Approximation- and stochastic-dominated zones

G10 and G11 show that dominance alone does not cause a gap. The live obstruction is cross-type: one nuisance is uncertain through an approximation ball while the opposite nuisance is uncertain through class learnability.

## Quantifier and nonemptiness audit

- The ratios use the same `sup_F inf_hat-theta sup_P` experiment; they do not compare anchored-pilot and class-tailored models.
- The mixed rows can be witnessed by a singleton class thickened by an `L2` ball on the approximation side and a bounded finite/sparse class on the stochastic side. Hence they are not empty formal corners.
- The values are budget upper bounds. The gap is a theorem gap about worst classes admitted at those upper budgets, not a claim that every individual distribution attains every radius.
- Because `x^3,x^4,x^5 >> q` in G12--G14, the divergence is not a constant, notation choice, or parametric-boundary artifact.

## Lattice verdict

The full four-budget gap is **well-defined but localized** after arXiv:2607.21541v1. It is no longer four independent open phenomena: pure approximation and pure stochastic faces are closed. The surviving cells are the two mirror mixed approximation--stochastic faces. Closing both with one theorem would require a common mechanism that handles both directions without importing a second learner oracle or structural assumption.
