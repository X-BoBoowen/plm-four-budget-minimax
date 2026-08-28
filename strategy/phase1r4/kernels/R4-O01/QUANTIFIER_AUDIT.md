# R4-O01 Quantifier Audit

## 1. Normalized statement

For a fixed frozen instance `I`, let `S_FP(I,T)` be the length-`T`
full-precision statistic and `S(I,T,M)` the statistic of a run that uses one
integer mantissa precision `M` at every step.  Let

`SubLog={M:N->Z_{>=0}: M(T)/log_2(T)->0}`.

The positive claim is exactly

```text
exists I, alpha>0, c>0, C>0, T0
  such that
  [for all T>=T0, S_FP(I,T) <= C T^(-alpha)]
  and
  [for all M(.) in SubLog, limsup_{T->infinity} S(I,T,M(T)) >= c].
```

The dataset, initialization, cyclic order and rational optimizer parameters in
`I` are chosen once and are independent of both `T` and the schedule.  A
length-`T` run restarts from that same initialization and uses the one value
`M(T)` throughout.

## 2. What the universal schedule quantifier entails

1. Every constant schedule belongs to `SubLog`.  A positive witness therefore
   needs `limsup_T S(I,T,M)>=c` for every fixed integer `M`, including `M=0`.
2. `SubLog` also contains every arbitrarily slowly diverging integer schedule.
   Residual floors `r_M>0` are not enough if an admissible schedule can track
   `r_M->0` while also reaching the corresponding long-time regime.
3. The claim is a `limsup` claim, not an eventual pointwise lower bound.  It
   permits good horizons for each schedule.  Conversely, a subsequence that
   depends on the schedule does not give the common `c` without uniformity.
4. The sufficient certificate `S(I,T,M)>=c` for all large `T` and all
   `M<=c_0 log_2 T` is strictly stronger and would settle the claim cleanly.
5. Fixed-`M` limit cycles do not settle schedules with `M(T)->infinity`.

## 3. Logical negation and valid falsifier

The literal negation is

```text
for every fixed instance I and every alpha,c,C>0,
  either the asserted full-precision polynomial rate fails,
  or there exists M(.) in SubLog with
       limsup_T S(I,T,M(T)) < c.
```

For the intended all-class falsifier it is enough, and cleaner, to prove:

```text
for every fixed I for which S_FP(I,T)<=C T^(-alpha) eventually,
there exists an integer M(.) in SubLog such that S(I,T,M(T))->0.
```

Stability of one instance, or only full-rank/strongly convex/interpolating
instances, does not have this quantifier form.

## 4. Finite-horizon consistency is insufficient

For each fixed finite `T`, the round-to-nearest envelope tends to zero as
`M->infinity`.  Because `epsilon>0`, every denominator is defined and the
finite composition of update maps is continuous in the finitely many rounding
errors.  Hence `S(I,T,M)->S_FP(I,T)` for each fixed `T`, under the standard
nearest-floating-number exponent-boundary convention.

This pointwise fact does **not** produce a sublogarithmic falsifying schedule.
The precision needed for a length-`T` trajectory may grow as `Omega(log T)` or
faster because recurrent state and trajectory errors can be amplified.  A
diagonal choice is valid only after proving its precision is `o(log T)`.

## 5. Quantizer boundary convention

The frozen wording uses `e=floor(log_2 x)` to set the binade grid.  At the upper
midpoint, round-to-nearest can carry significand `2` into the next binade.
Treating the upper endpoint as the same real number `2^(e+1)` makes `Q_M`
single-valued and is the standard ties-to-even interpretation.  Prohibiting
carry while requiring nearest rounding would be inconsistent.  Subsequent
envelopes handle this exponent-transition branch explicitly without clipping.

## 6. Audit verdict

The positive claim is logically coherent but exceptionally strong.  No
quantifier contradiction closes it.  The falsifier must be all-class and
produce an actual sublogarithmic schedule; the construction must handle every
such schedule with common constants.
