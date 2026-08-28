# Exact Max-Radius Four-Cell Partition

Let

```text
L_O={x<=y}, L_R={y<x},
S_O={C_rad(s vee h_n)<=eta}, U_O={C_rad(s vee h_n)>eta},
S_R={C_rad(t vee h_n)<=eta}, U_R={C_rad(t vee h_n)>eta}.
```

The four cells are `L_O intersect S_O`, `L_O intersect U_O`, `L_R intersect S_R`, and `L_R intersect U_R`.

## Exhaustion

For real `x,y`, exactly one of `x<=y` and `y<x` holds. Conditional on the O side, exactly one of the weak and strict `bar_s` comparisons holds. Conditional on the R side, exactly one of the corresponding `bar_t` comparisons holds. Hence every legal public tuple lies in at least one of the four cells.

## Disjointness

Opposite orientation cells cannot intersect because `x<=y` contradicts `y<x`. The two O cells cannot intersect because `bar_s<=eta` contradicts `bar_s>eta`; similarly for the R cells. Hence every pair of distinct cells is disjoint, and the frozen action is unique.

## Required boundaries

- `x=y`: only `x<=y` holds, so the point is uniquely O-side.
- `bar_s=eta`: O-safe, not O-unsafe.
- `bar_t=eta`: R-safe, not R-unsafe.
- All budgets zero: `x=y=0`, so the point is O-side. Its safe/unsafe status is exactly `C_rad h_n<=eta` versus `>eta`.
- `n=1`: `h_1=1`; the same comparisons still produce one unique cell. The likely unsafe verdict under the frozen small `eta` is a consequence, not a separate branch.
- `s=0`: `bar_s=C_rad h_n>0`; the exact weak/strict comparison remains exhaustive.
- `t=0`: `bar_t=C_rad h_n>0`; the same holds.
- Empty law class: the public selector remains defined; any universal risk assertion over the empty class is vacuous.

No radius identity, continuity limit, active cap, or sample-dependent event is used in the partition.

