# Frozen K2 Terminal Rules

Freeze time: `2026-08-23T16:28:23.0110761+08:00`.

Status: `FROZEN / EXACTLY ONE TERMINAL REQUIRED`.

## Terminal A

`Q1 O-BRANCH EXPECTED-L1 ORACLE BOUND CERTIFIED`

Allowed only if every fatal gate passes, the learner is Borel on every
sample, normalization is exact on the good event, the O proof is line
complete, and no assumption/rate/tuning change survives.

## Terminal B

`FROZEN O ESTIMATOR NOT WELL-DEFINED OR NOT BOREL`

Required when the current normalization or optimization interface cannot
define the frozen estimator as a sample-Borel learner.

## Terminal C

`O-BRANCH REQUIRES STRONGER ASSUMPTION OR RETUNING`

Required when closure is possible only by changing a frozen assumption,
radius, denominator, tuning constant, tolerance, branch, or fallback.

## Terminal D

`O-BRANCH RATE OR CORRECTNESS COUNTEREXAMPLE CERTIFIED`

Required only with an exact legal Q1/M1 instance or exact contradiction.

## Terminal E

`O-BRANCH EXPECTED-L1 CLOSURE INCONCLUSIVE`

Required when no earlier terminal applies but a first indispensable
implication remains unproved.

The terminal is selected by logical status, never by desired progress.

