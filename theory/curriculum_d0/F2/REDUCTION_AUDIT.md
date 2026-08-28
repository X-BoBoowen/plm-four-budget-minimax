# F2 pre-probe reduction audit

| Gate | Attack | Pre-probe disposition |
|---|---|---|
| S1 incremental/BCH | Set images still use sample maps, but access is not summarized by a commutator. | **Pass to S2.** |
| S2 switched/hybrid | Exact prefix cell reachability is a generic guarded piecewise-polynomial problem. | **High-risk conditional pass:** needs a lower-dimensional ML-specific certificate. |
| S3 graph/automata | A cell-prefix graph plus BFS is the direct finite-horizon encoding. | **High-risk conditional pass:** the function consequence must not be graph reachability alone. |
| S4 probability | Positive measure must be a box proof, not independent activation probability. | **Pass to probe.** |
| S5 linearized/kernel | Revival crosses gates and is absent from a static kernel. | **Pass**, subject to a native witness. |
| S6 feature-learning theorem | Tian's observer theorem and AGF are close but assume stationarity or population fast-slow structure. | **Conditional pass:** access-to-basin lift is not supplied by them. |

Exact reduction map: time-expanded activation cells with semialgebraic image
edges.  The proposed binary access signature is acceptable only if it predicts a
function consequence beyond this full graph.  Failure of either necessity or
sufficiency is fatal to the current target.

