# DIMSEL-K0 test ledger

## Tests-first record

Tests for legal count enumeration, absent-category exclusion, known equality,
known regular tetrahedron behavior, PSD rejection, covariance coordinates and
floating SDP residuals were written before the corresponding implementation
was accepted.  An extreme one-small-mass solver failure was reproduced by a
new failing regression test before adding the fallback/status handling.

## Fresh suite contents

| Test | Evidence class | Expected outcome |
|---|---|---|
| four-category count enumeration | exact | exactly 20 unique counts |
| absent-category grid | exact | no count uses a zero-mass category |
| two-point equality | exact known feasible | ratio `1/5` |
| uniform regular tetrahedron | exact sanity | ratio `1/9`, not worst case |
| rational PSD/indefinite checker | exact known feasible/infeasible | accepts PSD, rejects indefinite |
| categorical covariance | exact | correct `3x3` entries |
| uniform floating SDP | rational-versus-float | value near `1/9`, residual valid |
| three chart representatives | exact | weights sum one, residual matrix zero |
| denominator-36 ordered grid | exact regression | every tested mass gets zero residual |
| affine moment dimension | exact | rank six at uniform mass |
| four lower families | exact | all legal losses replay; ratio `1/5` |
| compact falsifier | heuristic plus exact replay | zero promoted strict witnesses |
| extreme small mass | solver-failure semantics | returns status/value, no math inference |

An independent SymPy replay simplifies every chart's weight-sum residual and
all nine target-centred moment residuals to literal zero; its output is
`output/symbolic_audit.json`.

## Result

Fresh suite: `13 passed`; one explicit warning records the ill-conditioned SCS
fallback.  The warning is not suppressed because it is part of the numerical
audit trail.

## Extended falsifier summary

- mass instances: `341`;
- numerically valid records: `329`;
- invalid solver records: `12`;
- raw records above `0.200001`: `3`, all rejected by the validation filters;
- maximum valid value: `0.2000000000186264`;
- minimum valid PSD residual: `-2.730328040045916e-9`;
- exact strict counterexamples promoted: `0`;
- exact lower-witness slacks: all `0`.

Search non-hit is not a theorem.  The exact upper result is independently
proved by the symbolic charts.
