# Large-Budget and Small-n Partition Audit

## Intended finite partition

The source reductions suggest the following exhaustive proof cells:

1. `n<n0`: bounded loss is absorbed by `C q`.
2. reference HCS radius above `1/C_T`: a corresponding one-learner/source
   envelope is bounded below by a fixed constant, unless another budget-only
   procedure is selected.
3. O: `x<=y`, `y>=K_edge h_n`, small `bar_s`.
4. R: `y<x`, `x>=K_edge h_n`, small `bar_t`.
5. edge: the relevant larger total is below `K_edge h_n`, so
   `D=xy=O(h_n^2)=O(q)`.
6. source A/D cells outside TAME eligibility.

Cells 1--5 can be covered at the level of rate algebra. Large reference
budgets make A or D at least a fixed amount or make the alternative source
procedure constant-factor competitive. The O/R edge construction avoids a
linear `h_n` leakage.

## Non-exhaustion under the frozen D rule

Cell 6 is not valid as frozen. The exact family in
`BRANCH_SELECTION_LEMMA.md` has

\[
y=1/2,\quad x=n^{-1/4},\quad \bar s=h_n,
\]

so it is neither small `n`, an HCS-large cell, nor a small-total edge. O is
available, A is safe and within factor two of D, but the frozen exact-score
rule uniquely selects the denominator-degenerate D estimator.

The loss is one while `q+L_star` tends to zero. Thus no bounded-loss or
large-envelope argument absorbs the failure.

## Required but unauthorized repair

A complete partition would pre-register D only when its population
normalization is guaranteed away from zero by a sufficiently small declared
propensity total; when that total is large, A is constant-factor competitive
with D. This is a branch-rule amendment, not a missing line of the frozen
proof. It cannot be inserted in R1.

## Verdict

`THE FINITE PARTITION IS NOT EXHAUSTIVE FOR THE FROZEN ESTIMATOR`.

