# Counterexample Results

All positive certificates below use exact rational algebra. Search non-hits are labelled zero evidence.

## A1 — same scope spectrum, different collapse threshold

Keep `Sigma=V=1`, `mu=1`, the same two-domain/two-expert gate, and set `y=c phi`. Then `M=c^2` and `lambda_c=2c^2`. Choosing rational `c=1` and `c=2` gives identical `V` spectrum but thresholds `2` and `8`. This confirms that scope curvature alone cannot control specialization; the paired task operator is essential. It does not attack the frozen generalized-pair theorem.

## A2 — same generalized eigenvalues, different global minimizers

Certified T5 pair:

| Field | Population A | Population B |
|---|---|---|
| support `phi=y` | `{-1,+1}` | `{-2,0,+2}` |
| weights | `(1/2,1/2)` | `(1/8,3/4,1/8)` |
| `Sigma,V,M` | `(1,1,1)` | `(1,1,1)` |
| `mu,lambda` | `(1,8/9)` | `(1,8/9)` |
| feasible `t^2` | `[0,1]` | `[0,1/4]` |
| global minimizer | `t^2=1/2`, interior | `t^2=1/4`, boundary |

All centering, probability, moment, simplex, derivative, and objective residuals are zero. **Consequence:** the universal full/interior/no-specialization spectral phase diagram is false; the exact collapse threshold survives.

## A3 — higher-order reversal of local collapse prediction

No such reversal can occur at or above the frozen `lambda_c` under A1--A12: T3's exact resolvent inequality is a proof certificate over the full feasible polytope. This is not a search non-hit. T5 shows that higher-order/support geometry can change which nonzero phase is global below `lambda_c`.

## A4 — cross-expert coupling creates an extra phase

For the frozen constant-expert squared-loss model, cross-expert coupling is retained exactly in `K^T Sigma K` inside the resolvent. T3 controls only the symmetry boundary and is insensitive to how many nonzero phases occur below it. No certified `E=3` enumeration was executed, so there is no finite-search evidence about the number of post-threshold phases and no such claim is made.

## A5 — scope refinement nonmonotonicity

Impossible for selected F-A under the frozen population semantics by exact T1/T6: `V_T-V_S` is a conditional covariance and PSD. The F-B hard-soft branch does admit negative increments; the exact top-1-consistent witness has gap `-23/400`, which is why F-B was not selected.

## A6 — symmetric stationary point is nonglobal

This occurs exactly for every `lambda<lambda_c`: symmetry is stationary by bilinear symmetry but T3 constructs an arbitrarily small rank-one feasible descent direction. It supports rather than refutes the frozen theorem.

## A7 — old scalar threshold fails in a legal finite model

Ruled out for the exact embedding by algebraic identity T4 and fraction tests: `Sigma=V=M=1` gives `lambda_c=2/mu`, and the reduced objective is byte-for-symbol identical to the frozen kernel. This is a proof-backed certificate within the embedded model, not an empirical non-hit.

## Counterexample-gate verdict

One certified counterexample kills the overbroad complete spectral phase diagram. No certified counterexample hits the frozen native scope identity or the exact global symmetry threshold. The surviving result is deliberately narrower and stronger where it speaks: global collapse is characterized; nonzero phase type additionally needs support geometry.
