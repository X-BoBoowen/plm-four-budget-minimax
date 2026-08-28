# F2 validation

CPU-only exact rational validation for the frozen F2 probe.  Five tests were
written first and failed because the implementation was intentionally absent;
all passed after the minimal implementation.  The region certificate uses
symbolic interval extrema of an affine preactivation, not a grid.

Final status: 5 tests passed.  Point-trajectory checks do not certify a
continuum; the positive-measure dead box is certified separately by strict
inequalities.

