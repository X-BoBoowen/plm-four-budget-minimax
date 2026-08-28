# Single Correction Falsifier

## Method

One falsifier attacked all ten registered surfaces analytically. Exact rational scans were used only to detect transcription errors and reproduce a predicate disagreement; non-hits carry no proof weight.

## Findings

1. **Additive/max eligibility.** A target-level drift in original K3 is certified. For frozen `C_rad>2`, `delta=eta/C_rad`, choose `(a,s,b,t)=(0,2delta,2delta,0)` and sufficiently large `n` with `h_n<=eta(C_rad-2)/C_rad^2`. K3 additive radius is at most `eta`, while the authoritative max radius is `2eta`. K3 runs O; the authority returns zero.
2. **Corrected partition.** Weak/strict radius comparisons nested under the exact orientation partition have no gap or overlap. Exact diagnostic violations: zero.
3. **Max-unsafe with `q+X -> 0`.** Impossible: if `h>delta`, then `q>delta^2/2`; otherwise max-unsafe forces `s>delta` or `t>delta`, and orientation gives `X>delta^2/4`.
4. **O certificate mismatch.** None. Radius, ordering, equality, branch estimator, constants, tolerances, fallback, and clipping match O-K2 exactly.
5. **R certificate mismatch.** None; the corresponding R-K1 fields match exactly.
6. **Tie `x=y`.** Both authority and correction assign the tie to O.
7. **Safe equality.** Both use a weak safe inequality. Exact proxy reproduced `bar_s=eta` as eligible.
8. **Zero budgets/small `n`.** The max partition remains defined. Unsafe small samples are paid by the log floor; safe points use their exact branch certificate.
9. **`W/X`.** Radius-independent analytic proof gives `W<=24X`; no grid violation occurred.
10. **Q1 order.** The estimator is constructed separately inside each fixed pair's infimum before the outer supremum. No common-estimator requirement or minimax exchange appears.

## Verdict

The falsifier certifies the original K3 estimator drift but finds no counterexample to the corrected authoritative max-radius selector or its global upper theorem. The decisive positive evidence is analytic, not the diagnostic non-hit.

