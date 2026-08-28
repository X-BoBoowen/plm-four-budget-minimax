# RBF-C0 One-Bridge Audit

## Classification rule

The labels are those frozen in `AUDIT_PROTOCOL.md`. An item is a separate
bridge when proving it would require a new implication not supplied by the
same source theorem or by routine concentration after fixed predictable
quantities are available.

| Component | Source status | RBF-C0 label | First missing implication | Independence judgment |
|---|---|---|---|---|
| 1. Stationary-bandit endogenous exploration | Robertson Lemma 4.1 and Theorem 4.2 prove infinite sampling and convergence a.s.; Appendix E gives a rate only after implicit `tau`. Mei et al. give a quantitative expected rate only for a problem-specific small step. | `NEW NONSTANDARD THEOREM` | Convert arbitrary-rate qualitative exploration/progress domination into an explicit uniform high-probability entrance quantile with visible `eta`, gap, initialization, and action dependence. | Core bandit bridge; it is already nonstandard before an MDP is present. |
| 2. Nonstationary return process | Robertson Theorem C.4 and Theorem E.2 handle rewards converging to limits, but the time at which the drift is below `Delta/3` is existential. | `NEW NONSTANDARD THEOREM` | Quantitatively control an adaptively generated, policy-dependent return process at the rate required by the earlier-stage bandit argument. | Independent of the stationary-bandit bridge: the reward process is created by later policy iterates. |
| 3. Multi-action potential | Robertson proves all actions are sampled infinitely often and removes ties qualitatively. No uniform arbitrary-rate potential bound is stated. | `NEW NONSTANDARD THEOREM` | Establish quantitative simultaneous log-odds control without assuming a unique optimal arm or a lower-bounded action probability. | May be packaged with component 1, so it is not separately counted for the minimal two-bridge conclusion. |
| 4. Quantitative reachability | Lemma 5.1 is almost-sure infinite visitation of every reachable state-action pair. | `NEW NONSTANDARD THEOREM` | Turn endogenous action probabilities and transition reachability into high-probability predictable visit counts at all stages. | Independent state-visitation layer; standard concentration applies only after a usable predictable lower bound exists. |
| 5. Finite-horizon backward induction | Theorem 5.2 supplies qualitative induction; Theorem E.3 waits for stagewise `Q` error below `Delta/3`. | `NEW NONSTANDARD THEOREM` | Propagate explicit later-stage policy/value rates through adaptive returns without circularly assuming the earlier-stage burn-in. | Independent of stationary-bandit progress and not a mechanical union bound. |
| 6. Post-burn-in average-rate conversion | Appendix-E summation and the exponential/logistic comparison convert established post-`tau` control to `O(log T/T)`. | `SOURCE QUANTITATIVE` | Insert explicit constants and sum pre-burn-in loss once valid componentwise quantiles exist. | Standard/source-backed after the preceding bridges; not independently fatal. |

## Minimal dependency cut

Even granting all multi-action bookkeeping to the stationary-bandit bridge,
Residual A still needs both:

1. a new quantitative arbitrary-rate stationary-bandit entrance theorem; and
2. a new quantitative adaptive nonstationarity/backward-induction theorem
   that supplies the stagewise `Delta/3` times.

Neither theorem implies the other. A bandit result has no policy-dependent
downstream return, while qualitative backward induction has no finite-time
control without a bandit entrance law and explicit later-stage rates.
Quantitative reachability is a third credible obligation unless it can be
absorbed into the second theorem.

## Verdict

The single-bridge gate fails with at least two independent
`NEW NONSTANDARD THEOREM` obligations. The fact that Robertson et al. place
the qualitative ingredients in one proof architecture does not merge their
quantitative lifts.

Controlling implication:

`RBF-C0 KILL — RESIDUAL REQUIRES MULTIPLE INDEPENDENT BRIDGES`.
