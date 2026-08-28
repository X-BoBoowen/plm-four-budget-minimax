# Four-Cell Partition Proof

Let

```text
L_O={x<=y},   L_R={y<x},
S_O={bar_s<=eta}, U_O={bar_s>eta},
S_R={bar_t<=eta}, U_R={bar_t>eta}.
```

The four frozen cells are `L_O intersect S_O`, `L_O intersect U_O`, `L_R intersect S_R`, and `L_R intersect U_R`.

## Exhaustion

The real-number trichotomy, with equality assigned to the first predicate, gives exactly one of `x<=y` and `y<x`. Conditional on `x<=y`, exactly one of `bar_s<=eta` and `bar_s>eta` holds. Conditional on `y<x`, exactly one of `bar_t<=eta` and `bar_t>eta` holds. Applying these two binary partitions proves that their four intersections cover the full public parameter domain.

## Pairwise disjointness

Two cells on opposite O/R sides cannot intersect because `x<=y` and `y<x` are contradictory. The two O cells cannot intersect because `bar_s<=eta` and `bar_s>eta` are contradictory. The two R cells cannot intersect for the same reason with `bar_t`. Hence every pair of distinct cells is disjoint, and exactly one frozen action is defined.

## Boundary audit

- `x=y`: `x<=y` is true and `y<x` is false, so the point lies uniquely on the O side.
- `bar_s=eta` on the O side: it lies in O-safe, never O-unsafe.
- `bar_t=eta` on the R side: it lies in R-safe, never R-unsafe.
- `x=y=0`: because the budgets are nonnegative, this forces `a=s=b=t=0`; it lies on the O side and is classified by the exact `bar_s<=eta` test.
- All budgets zero: this is the preceding case. It may be O-safe for sufficiently large `n` or O-unsafe for small `n`; it is never unclassified.
- `n=1`: `h_1=sqrt(log e)=1`, so the same public comparisons still give exactly one cell. Whether the cell is safe is determined by the frozen constants, not by an extra small-`n` rule.
- Empty legal model class: the public point still lies in exactly one cell. If `P(Gamma)` is empty, the universal risk assertion over that class is vacuous; this does not create a selector gap or authorize a new branch.

No active cap, sample realization, or nuisance value changes this partition.

