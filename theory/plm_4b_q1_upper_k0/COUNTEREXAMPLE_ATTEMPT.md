# Unique Adversarial Falsifier

Target: two bounded, countably represented M1 difference classes with small
individual all-radii complexities but amplified data-dependent two-sample
calibration or joint product process.

## Attacks

1. **Finite sign dictionaries.** D2 may select a sign/coordinate, but the D1
   event is uniform over the whole represented dictionary. Analytically,
   `|Z(hat f)|<=sup_{f in H}|Z(f)|`; independence then preserves the same
   conditional failure bound. No selection amplification survives.
2. **One-hot/disjoint supports and rare atoms.** Their mass and dictionary
   size enter the localized Rademacher complexity. Below the critical radius,
   the proof uses the `delta_z`-ball bound `K delta_z^2`; it never claims the
   process vanishes. Rare unseen atoms therefore do not violate the target
   without violating the all-radii bound.
3. **Large product/joint class.** The actual U15--U17 algebra contains only
   `xi f`, `m0 f`, fixed-comparator products and `f^2`.  There is no supremum
   over `(f,g)` with both entries varying. The edited vector is controlled by
   the objective identity rather than assigned a function class. A high-
   complexity abstract product class is therefore not an instance of the
   frozen target.
4. **`s,t ->0`.** The event radius retains `h_n` and `sqrt(z/n)`.  The target
   predicts a stochastic floor, not zero deviation, so no contradiction is
   obtained.
5. **Loss of centering.** D2 outcome multipliers use
   `xi=Y-m0(X)` with `E[xi|X]=0`.  After conditioning on D2 and D1 covariates,
   `hat m` is fixed while `E[u_i|X_i]=0`.  The construction never conditions
   on the centered treatment before applying the bound.

## Certificate

For every proposed D2-selected represented index,

`P{|Z_1(hat f(D2))|>r | D2}
 <=P{sup_{f in H}|Z_1(f)|>r | D2}`.

The right-hand probability is bounded by the frozen all-radii lemma uniformly
in the D2 realization.  This exact dominance eliminates the only possible
selection-amplification route.  The remaining product routes are absent from
the forward term inventory.

Verdict: `NO LEGAL FALSIFIER; THE PRE-REGISTERED MECHANISMS ARE ANALYTICALLY EXCLUDED`.

