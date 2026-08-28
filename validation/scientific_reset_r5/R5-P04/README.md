# R5-P04 Validation Contract

The validator will use Python `Fraction` arithmetic for all rational threshold,
derivative, and objective comparisons. Tests must include known symmetric,
interior-rational, and boundary-specialized regimes, plus intentionally false
expected regimes. Irrational stationary points will be marked `SYMBOLIC_ONLY`
unless certified by rational square bounds.

Executed artifacts: `code/test_probe.py`, `code/probe.py`, and
`outputs/outputs.json`. Tests preceded implementation.
