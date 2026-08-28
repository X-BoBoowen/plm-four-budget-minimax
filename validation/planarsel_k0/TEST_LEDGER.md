# PLANARSEL-K0 test ledger

## Ordering and scope

`SEARCH_SPEC.md` and all six unit tests were written before the enumerator or
heuristic falsifier was run.  The test suite was then executed before either
output command.  All continuous outer searches remain heuristic.

## Fresh test run

Command: bundled Python, `python -m unittest -v test_planarsel_search.py`.

Initial mathematical suite: `6/6 PASS` in `0.002s`.

The later evidence-format audit found that the first saved heuristic JSON was
a hand-compressed summary even though the search function retained complete
candidate records.  A seventh regression test was written first and observed
to fail with `KeyError: 'results'`.  The same frozen seed/sample count was
then rerun to save the unabridged program payload.  Fresh result:
`7/7 PASS` in `0.002s`.

| Test | Expected | Result |
|---|---|---|
| asymmetric two-point rational witness | `R3=1/5` | PASS |
| equilateral-Gram three-point rational witness | `R3=1/5` | PASS |
| four-point rational witness | `R3=1/6` | PASS |
| equal-mass triangle feasible zero | count `(1,1,1)`, numerator zero | PASS |
| zero/negative/wrong-sum masses, zero variance, dimension mismatch | explicit exception | PASS |
| rational/float parity, residual fields, `m=6` count size | error `<1e-12`, residuals present, 56 counts | PASS |
| saved heuristic certificate schema | complete candidate fields for every `m=2,...,6` | PASS after unabridged rerun |

The exact enumerator independently reports mass-sum zero, strict positivity,
positive variance, count-vector cardinality, and count-sum residual zero.  A
test-first certificate-completeness fix also makes each exact record retain
its points, masses, and Gram matrix; the failing `KeyError: 'points'` was
observed before the minimal return-schema change.  `exact_output.json` is the
unabridged regenerated program payload.

## Exact enumeration

For the frozen L1--L3 witnesses, every count vector was enumerated with
integer fractions.  Results are in `exact_output.json`.  The labels
`EXACT_RATIONAL` apply only to these fixed instances, not to a continuous
parameter family or global optimum.

## Heuristic falsifier

For each `m=2,...,6`, 30,000 seeded instances were sampled (150,000 total),
including Dirichlet rare-mass and nearly collinear strata.  Every instance
enumerated all admissible three-count vectors.  The largest observed ratios
were respectively

```text
m=2: 0.1999934854380761
m=3: 0.1999798469842958
m=4: 0.1988230358492399
m=5: 0.1960474193217980
m=6: 0.1977220228674816
```

No float candidate exceeded `1/5`.  This is `HEURISTIC` diagnostic evidence
only.  It neither proves the upper bound nor certifies a global optimum.  The
analytic upper proof is independent of this non-hit.

The final `heuristic_output.json` now includes, for each best candidate,
support size, sample index, masses, coordinates, mean, variance, numerator,
ratio, minimizing count, count-vector cardinality, and mass/count residuals.

## Failure semantics audit

No solver was invoked, and there was no timeout or numerical exception in the
frozen run.  An optional later exploratory optimizer was unavailable because
SciPy was not installed; that environment fact was not interpreted as a
mathematical result.  No interval claim was made.
