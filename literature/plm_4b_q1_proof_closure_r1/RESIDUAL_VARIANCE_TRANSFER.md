# Residual-Variance Transfer Audit

The source lower model requires a distribution-specific constant variance
`v>=1/3`.  The frozen theorem instead fixes an arbitrary interval
`0<v_-<=v_+<infinity` and requires every hard law to have its variance in
that interval.  These statements are not equivalent.

## Candidate scaling and exact obligations

For a source law, a deterministic transformation

`T'=cT`, `Y'=dY`

produces `pi'=c pi`, `u'=c u`, `mu'=d mu`, `epsilon'=d epsilon`, and
`beta'=(d/c) beta`; its treatment variance is `c^2 v`.  Propensity budgets
scale by `c`, outcome budgets by `d`, and target separation by `d/c`.
Because `c,d` are fixed by the regularity tuple, rate equivalence might be
recovered with tuple-dependent constants.  A valid proof must still show,
for every budget boundary, that the transformed source hard pair stays
inside `[0,1]` budget cells, respects all envelopes, and yields each linear
and quadratic summand with one uniform positive constant.  The source does
not provide the hard-pair details needed for this verification.

For O, the current variance is `1-(t/64)^2`; for P the two labels have
variances `1-(b wedge s)^2/16` and `1`.  A common scaling does not put two
distinct P variances into an arbitrary singleton or sufficiently narrow
interval.  Label-specific scaling changes the observation channel and cannot
be inserted into the existing chi-square identity without a new derivation.

Finally, `|u|<=B0` implies `v<=B0^2`; a declared tuple with `v_->B0^2`
has no legal law.  Thus a nontrivial theorem needs a compatible/nonempty
regularity tuple even before lower construction.

No rate-preserving arbitrary-interval embedding and no impossibility theorem
was completed.  Verdict: `UNRESOLVED`; this excludes Terminal A but does not
by itself certify B or D.

