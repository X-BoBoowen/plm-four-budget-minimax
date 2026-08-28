# Periodic-orbit construction audit

## Frozen search executed

The primary `d=1,m=2,n=3` family used `x=(-1,0,1)`, 120 nonconstant label
triples, four step sizes, the two noncyclic representatives `ABC` and `ACB`,
and 27 central seeds from `{-1,0,1}^3`.  Newton iteration used the complete
tangent epoch derivative and was run separately for one- and two-epoch return.
It was candidate generation only.

### One epoch — HEURISTIC

- 960 label/step/order problems;
- 25,920 Newton starts;
- 4,212 converged seed hits in the first pairing scan;
- no pair with a positive-risk fully stable symmetric orbit for one order and
  a transversely unstable symmetric orbit for the other.

A deduplicated diagnostic pass found 4,007 strict positive-risk roots.  Some had
contracting tangent blocks; the smallest observed tangent spectral radius was
approximately `0.114563` for labels `(0,1,0)`, `eta=1`, order `ACB`, and base
point approximately `(0.373685,0.074272,0.375590)`.  Its transverse radius was
numerically one, not strictly below one.

### Two epochs — HEURISTIC

- the same 960 problems and 25,920 starts;
- 4,762 converged seed hits in the first pairing scan;
- no qualifying stability-reversal pair.

The deduplicated diagnostic pass found 4,342 strict positive-risk returns.  The
smallest tangent radius was approximately `0.497110`; its transverse radius was
again one within numerical precision.

The failed first heap summary was a deterministic reporting bug caused by
comparing dictionaries on tied scores; it was rerun with scalar-key sorting.
This execution failure has zero mathematical meaning.

## Exact interpretation

The repeated transverse unit radius is explained by the exact transport theorem
in `FULL_STABILITY_AUDIT.md`, not by the numerical non-hit.  Because that
theorem applies to every strict symmetric periodic return for every `n,m` in the
frozen envelope, expanding from 27 to all 343 seeds cannot produce a
*hyperbolically* attracting symmetric orbit.  Fatal gate 4 therefore stops
positive construction expansion.  No n=4 replacement is opened.

## T1 disposition

No positive-risk periodic root from the frozen grammar was promoted to an
exact rational or certified algebraic orbit.  The heuristic roots are evidence
that periodic returns are plausible, but they cannot support existence,
stability, or a theorem.  The exact equal-label zero-risk fixed point used in
tests is only a known-feasible validator and is outside the nonconstant-label
candidate generator.

**T1 result:** `HEURISTIC CANDIDATES; NO CERTIFIED NATIVE POSITIVE-RISK ORBIT`.
Search non-hit is not used as a negative theorem.

