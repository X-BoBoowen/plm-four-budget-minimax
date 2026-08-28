# R5-P01 Validation Contract

The validator will use integer/rational residues, not trigonometric floats, to
check component periods and LCM minimality. It will also check an exact
two-value swap average and a rationalized exponential-bound test only as a
one-sided numerical sanity check. The analytic mass proof remains authoritative.

Executed artifacts: `code/test_probe.py`, `code/probe.py`, and
`outputs/outputs.json`. Tests preceded implementation.
