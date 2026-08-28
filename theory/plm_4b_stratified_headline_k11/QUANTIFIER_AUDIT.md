# Quantifier audit

| Item | Required order/scope | Audit |
|---|---|---|
| Public class pair | outer \(\sup_\Gamma\) over authoritative nonempty pairs | PASS |
| Estimator | \(\inf_{\delta_\Gamma\,\mathrm{Borel}}\), may depend on public \(\Gamma\), budgets, \(\rho\) | PASS |
| Data law | inner \(\sup_{P\in\mathcal P(\Gamma)}\) | PASS |
| Sample size | \(2n\) observations, all integers \(n\ge1\) | PASS |
| Loss | \(\mathbb E_P|\widehat\beta-\beta(P)|\) | PASS |
| Budgets | every fixed known \((a,s,b,t)\in[0,1]^4\) | PASS |
| Interior constants | exist after fixing \(\rho\), before \(n\), budgets, \(\Gamma\), and \(P\) | PASS |
| Lower witnesses | different public pairs may witness different terms under the same outer supremum | PASS |
| Empty stratum | statement of nonexistence, not a numerical minimax value | PASS |
| Saturation upper | every nonempty public pair | PASS |
| Saturation lower | one legal singleton pair inside the outer supremum | PASS |

The upper estimator is fixed before the unknown law. Each lower bound has the same loss, sample convention, model and scalar risk. The maximum step does not require a common hard pair. No claim covers unknown-budget adaptation, one-sample cross-fitting conventions different from \(2n\), computational efficiency, or a data-driven choice of \(rho\).

