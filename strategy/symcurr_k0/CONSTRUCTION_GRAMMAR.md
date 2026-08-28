# SYMCURR-K0 construction grammar

**Frozen:** `2026-08-12T14:08:31.9758104+08:00`.

## Lexicographic route

1. `n=2` is obstruction-only. Compare `AB` and `BA` as cyclic rotations; do not use them for a positive asymptotic separation.
2. The first and primary construction family is `d=1,m=2,n=3` with representatives `ABC` and `ACB` of the two cyclic classes.
3. `m=3` only repeats/audits the certified mechanism; it cannot repair an `m=2` failure.
4. `d=2` is audit-only for neutral directions, not a replacement search.
5. `n=4` is permitted only after a proof that the entire frozen `n=3` algebraic family is obstructed. A numerical non-hit is insufficient, so no escalation follows from a non-hit.

## Frozen finite candidate generator

- primary input locations: `x=(-1,0,1)`;
- labels: each `y_i` in `{-2,-1,0,1,2}`, excluding three equal labels;
- step sizes: `eta in {1/8,1/4,1/2,1}`;
- symmetric starting/candidate coordinates for heuristic seeds:
  `a,w,b in {-2,-1,-1/2,0,1/2,1,2}`;
- epoch period: one or two epochs;
- parameter certification box: `|a|,|w|,|b|<=4` on the symmetric base;
- strict gate margin target: at least `1/64` for a rational certificate, or a certified positive algebraic lower bound;
- risk gap target: at least `1/64`;
- open-neighborhood certificate target: rational sup-norm radius at least `2^-16`;
- frozen natural initialization box: all neuron coordinates independently uniform on `[-4,4]`; paired curricula receive the identical draw.

Heuristic root finding may start from the displayed finite seeds. A positive orbit requires exact rational return or polynomial equations plus isolating intervals/Krawczyk-style certification. The finite seed grid is never called an exhaustive continuum proof.

## One falsifier

Attempt to prove that every certified order-dependent transverse effect in this grammar is a cyclic phase shift, fixed-branch monodromy, lacks full attraction/open probability, or fails to enter a lower-risk functional-specialization basin.

