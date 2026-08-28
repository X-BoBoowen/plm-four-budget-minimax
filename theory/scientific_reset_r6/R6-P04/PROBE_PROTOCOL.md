# R6-P04 Frozen Probe Protocol

## Authorized execution

1. Analytically derive the four B1 clauses.
2. Independently audit each matched surrogate.
3. Attack the first B2 implication with the frozen width/cone assumptions.
4. Execute the one-sided standard-reduction falsifier.
5. Optionally run one exact-rational CPU cross-check after test-first implementation.

## Stopping/certificate rules

- A false B1 clause stops the positive route and records the counterexample.
- A complete B1 proof is `ANALYTIC`, not automatically a signal.
- A B2 counterexample or need for a new initialization/assignment assumption kills the paper-level route.
- Search non-hit, numeric curves, floating equality and code failure are zero evidence.
- Exact validation must use rational arithmetic and report formula residuals separately.

## Predeclared test cases

- **Crossing positive:** `w0=1`, `c=1`, `eta=1/2`, `m=2`, `n=2`; crossing occurs at `k_*=2`, `w_A=-1/2`, and the target B-loss ratio is `1/16`.
- **No crossing negative:** `w0=1`, `c=1`, `eta=1/10`, `m=1`, `n=2`; both schedules must agree.
- **Excluded degeneracy:** any rational tuple with an iterate exactly zero must be reported `boundary`, not forced into either theorem branch.
- **Residual output:** the validator must print the recurrence, loss-ratio and risk-gap residuals as exact fractions.

## No-drift boundary

No replay, stochastic refresh, random-neuron assignment, cone-coverage initialization, overparameterized mean-field limit or task-specific neuron oracle may be added after execution begins.

