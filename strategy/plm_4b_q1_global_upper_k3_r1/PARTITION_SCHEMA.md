# Frozen Max-Radius Partition Schema

Status: `FROZEN BEFORE PROOF`

Let `bar_s=C_rad(s vee h_n)` and `bar_t=C_rad(t vee h_n)`. The only four cells are:

| Cell | Exact public predicate | Action |
|---|---|---|
| O-safe | `x<=y` and `bar_s<=eta` | certified O |
| O-unsafe | `x<=y` and `bar_s>eta` | zero |
| R-safe | `y<x` and `bar_t<=eta` | certified R |
| R-unsafe | `y<x` and `bar_t>eta` | zero |

The proof must establish pairwise disjointness, exhaustion, and unique action on `x=y`, `bar_s=eta`, `bar_t=eta`, all-zero budgets, `n=1`, `s=0`, and `t=0`. No fifth cell or post-data rule is permitted.

