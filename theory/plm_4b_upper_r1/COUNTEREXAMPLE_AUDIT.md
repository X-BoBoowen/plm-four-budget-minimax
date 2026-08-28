# Counterexample Audit

## Registered attacks

1. zero stochastic radii versus the TAME logarithmic threshold;
2. nonclosed/nonconvex class and missing measurable selector;
3. `0/0` tuning ratios;
4. O/R selection on ties and imbalanced totals;
5. D normalization near or at zero;
6. source small-radius failure for large budgets;
7. tail cap and fixed initial-fit bad events;
8. loose declared budgets for easier actual classes.

## Results

- Attack 1 is neutralized at the rate level by the exact HCS bridge; the
  threshold enters quadratically.
- Attack 2 remains a literal-interface gap; it is not needed for the finite
  counterexample.
- Attack 3 is avoided for O/R by frozen eligibility, but the source itself
  does not define all zero ratios.
- Attack 4 passes for the O-versus-R subchoice by a factor-two inequality.
- Attacks 5 and 8 combine into the decisive exact counterexample.
- Attack 6 can be handled algebraically by source candidates only after a
  safe selector is specified.
- Attack 7 passes conditionally through clipping and the independent
  tail-integration lemma.

## Certified family

The full construction and budget calculations are in
`BRANCH_SELECTION_LEMMA.md`. Every ingredient is rational except the declared
sequence `r_n=n^-1/4`, which is used only to make `L_star` tend to zero. For
each fixed `n`, the law and singleton functions are exact.

The failure is samplewise: every D summand is zero, so no concentration,
solver, or limit approximation is involved.

## Scope of negative evidence

The witness refutes the frozen estimator theorem and its exact-score selector.
It does not refute the source minimax number, K2 lower laws, or the possibility
of a denominator-safe constant-factor A/D/TAME selector in a separately
authorized phase.

## Verdict

`CERTIFIED COUNTEREXAMPLE TO THE FROZEN GLOBAL BRANCH/ESTIMATOR; NO COUNTEREXAMPLE TO THE MINIMAX CHARACTERIZATION ITSELF`.

