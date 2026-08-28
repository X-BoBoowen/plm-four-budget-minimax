# PLANARSEL-K1 falsifier and certificate specification

## Purpose and evidence boundary

The computation attacks the sharp factor for `n=4,5,6` and checks proposed
finite certificates.  It does not prove a continuous positive theorem unless
a separate finite cell reduction and complete cell coverage are supplied.
Search non-hit, timeout, or solver status is diagnostic only.

## Exact objects

- Masses `p=(p_0,p_1,p_2)` are positive rationals summing to one.
- Geometry `G` is a rational symmetric `2x2` PSD matrix in edge coordinates.
- `Gamma_n` is enumerated completely as all nonnegative count triples summing
  to `n`.
- The exact falsifier slack is

\[
 \min_{q\in\Gamma_n}(q-p)^TG(q-p)
 -\frac{\operatorname{tr}(GM(p))}{2n-1}.
\]

A positive exact rational slack is a counterexample.  Zero or negative slack
is not a positive theorem over nearby masses/geometries.

## Certificate schemas

### Counterexample

Report `n`, rational `p`, rational `G`, both PSD principal-minor residuals,
`trace_GM`, every count-vector value, active minimizers, target, exact slack,
normalized ratio, and evidence label.  Every count vector must be present.

### Covariance-domination certificate

Report rational nonnegative weights keyed by count vectors, weight-sum
residual, `S=sum alpha A_q`, `cM-S`, its two diagonal entries and determinant,
minimum eigenvalue estimate only as an auxiliary float, and evidence label.
The exact PSD decision uses rational principal minors.

### Heuristic minimax point

Report `n`, floating `p`, normalized `G`, active count vectors, primal minimum,
target, signed slack, normalized value, optimizer stationarity/feasibility
residuals, seed, search budget, and `HEURISTIC_FLOAT`.  It may nominate a
rational candidate but cannot certify one.

## Pre-implementation tests

1. complete count enumeration and cardinality;
2. exact recovery of a known K0 `n=3` covariance certificate;
3. rejection of malformed weights and non-PSD geometry;
4. exact all-count-vector residual on a hand-checkable case;
5. rational-versus-float agreement;
6. mandatory residual/output fields;
7. a deliberately violated CD matrix must fail.

## Search frame

- Budgets: `n=4,5,6` only.
- Start with rational mass atlases of increasing denominator and adversarial
  boundary/equal-mass/integer-crossing cases.
- For each mass, solve the two-dimensional normalized primal heuristically;
  retain the worst point and all active counts.
- Rationalize only candidates with a safely positive floating slack, then run
  the exact exhaustive verifier.  Absence of such a candidate is a non-hit.
- Attempt fixed-`n` positive atlases only if active-basis formulas and exact
  coverage can be extracted; grid coverage is never called an atlas.

## Output files

- `output/falsifier_summary.json`: complete heuristic summary and any exact
  counterexample certificates.
- `output/cd_checks.json`: exact proposed CD certificates.
- `TEST_LEDGER.md`: failing-first and final test record.

