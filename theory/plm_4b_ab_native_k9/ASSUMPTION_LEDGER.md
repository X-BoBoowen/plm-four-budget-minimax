# K9 Assumption Ledger

## Native assumptions used

| Item | Status | Use |
|---|---|---|
| fixed `B0>=3` | authoritative | outcome alphabet and envelopes |
| fixed `0<v_-<B0^2`, `v_+>=v_-` | authoritative strict interior | positive three-point slack and `v0=v_-` |
| `c_rad` | authoritative but unused by hard singleton pair | complexity is identically zero |
| `N=2n` iid native tuples | authoritative | product testing experiment |
| expected absolute target loss | authoritative | Le Cam conversion |
| Q1 order `sup_Gamma inf_delta sup_P` | authoritative | one fixed public pair, then two fuzzy priors |
| M1 countable Borel interface | authoritative | singleton zero enumerations |
| budgets in `[0,1]^4` | authoritative | explicit constants and all-n partition |

## Construction choices, not added assumptions

- finite dyadic covariates and a finite Walsh subset;
- three-point treatment and binary bounded outcome;
- a public singleton pair;
- exact variance `v0=v_-`;
- information-theoretic Borel learners without runtime restrictions.

These are hard subfamilies inside the native model, not restrictions imposed
on the theorem's learner or full law class.

## Explicitly absent

No label-dependent class, latent-coordinate oracle, known nuisance truth,
realized approximation error, finite-variance union, unequal label variance,
large-`n` condition, extra margin from either strict-interior boundary,
polynomial-time restriction, or computational hardness assumption is used.

K5 supplies only the certified three-point slack.  K6 supplies only the
separate native `q` lower for branch closure.  K7/K8 supply state and scope,
not any K9 Gram or testing step.  The common-stochastic `M` component is not
studied.
