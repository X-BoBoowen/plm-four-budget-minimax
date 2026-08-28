# R5-P04-F0 exact validation

This directory contains only CPU-scale exact-rational checks for the frozen finite-domain theorem gate.

- `tests/test_exact_certificates.py`: seven `unittest` cases written before the implementation.
- `code/exact_certificates.py`: minimal `fractions.Fraction` identities and scalar certificates.
- `code/run_certificates.py`: deterministic certificate summary.
- `outputs/`: captured exact output and test report.

Run from the repository root:

`py -3.11 validation/r5_p04_f0/tests/test_exact_certificates.py`

`py -3.11 validation/r5_p04_f0/code/run_certificates.py`

The code certifies only the displayed finite rational instances. General T1/T3 are supported by analytic proofs; enumeration non-hits are never treated as proofs.
