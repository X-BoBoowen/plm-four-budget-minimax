# Frozen Four-Cell Partition Schema

Status: `FROZEN BEFORE PROOF`

The parameter space is to be partitioned only by the following four public cells:

| Cell | Public inequalities | Frozen action |
|---|---|---|
| O-safe | `x<=y` and `bar_s<=eta` | O branch |
| O-unsafe | `x<=y` and `bar_s>eta` | zero fallback |
| R-safe | `y<x` and `bar_t<=eta` | R branch |
| R-unsafe | `y<x` and `bar_t>eta` | zero fallback |

The proof must establish disjointness and exhaustiveness and explicitly audit:

- `x=y`;
- `bar_s=eta` and `bar_t=eta`;
- zero budgets;
- `n=1`;
- empty legal model classes.

No fifth cell, hidden tie breaker, or data-dependent eligibility event is permitted.

