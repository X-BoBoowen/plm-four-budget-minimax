# Proof audit

## Required obligation checklist

1. **Lemma 3.3 re-derivation:** completed line by line; it yields `v/t`, not
   `t v`. `EXACT PROOF`.
2. **Translation and RN derivative:** normalizer, sign, and shift verified in
   `ERROR_TRANSFER_IDENTITY.md`. `EXACT PROOF`.
3. **`p=delta_0`:** both noised scores are `-x/sigma^2`; it independently
   forces the `v/t` coefficient. `EXACT PROOF`.
4. **`v=0`:** `L=1`, all condition numbers one, coefficient discrepancy zero.
5. **`sigma downarrow 0`:** `t->1,a->0`; positive-noise `L2` norm remains
   infinite before the endpoint.
6. **`sigma uparrow 1`:** correct constant and Renyi factor diverge for
   nonzero reward; frozen constant tends to zero.
7. **`d=1`:** registered falsifier is fully one-dimensional.
8. **Bounded/smooth/gradient error:** pointwise bounded transfer proved;
   falsifier is smooth and a gradient.
9. **Tail localization:** compact bump on `[R,R+1]`; exact likelihood lower
   bound proves divergence.
10. **Measures:** `p_sigma`, `tilde p`, and `q_{v,sigma}` are kept distinct and
    related only by the proved translation.
11. **Time integration:** operator results are pointwise in `sigma`; the S1
    theorem uses grid/time aggregation.  No unjustified integration is made.
12. **Sampling assumptions:** selected Chen theorem's target-marginal norm,
    OU grid, initialization, discretization, support/projection, and metric are
    recorded.
13. **Non-applicability versus failure:** no actual sampler-failure conclusion
    is drawn.
14. **Independent check:** the general completed square and the
    `p=delta_0` Gaussian cancellation both give `v/t`.
15. **Reviewer-2 attack:** addressed below and in the dedicated red team.

## Second-route constant check

For `p=delta_0`, source correctness requires

`v/t+s_p(x+a v)=v/t-x/sigma^2-a v/sigma^2`.

Since `a/sigma^2=1/t`, this equals `-x/sigma^2`, the true target score.
Replacing `v/t` by `t v` yields `-x/sigma^2-a v`, a contradiction for every
positive noise and nonzero reward.  This check uses no source typography and
no density-normalizer algebra.

## Reviewer-2 questions

- **Could the source use a different time convention?** No.  Its Definition
  2.1 is the same `sqrt(1-sigma^2)X+sigma Z` convention frozen here.
- **Could `t v` be a harmless notation change?** No; the delta-base score is
  wrong by `a v`.
- **Does unbounded operator norm imply sampler failure?** No, and no such
  claim is made.
- **Are arbitrary error fields unrealistically adversarial?** The counterfield
  is `C^infinity`, compactly supported in a tail, and a gradient.  Still, this
  proves only the error-transfer boundary.
- **Is the `L^{2r}` result new?** No; it is exact Holder/Renyi duality and is
  classified as standard.
- **Can the wrong constant simply be fixed?** That would amend the frozen
  target after observing results.  It may be a separate future authorization,
  but it cannot save TILTERR-K0.

## Proof status

All algebraic/operator obligations are complete.  The frozen sampling route
is terminated by a false premise, not by an unresolved proof bridge.  No
floating-point or search non-hit is used as theorem evidence.

