# ALS-CORE-K0 validation

This directory contains the frozen-source-equivalent CPU validator. It uses generated factors only to evaluate exact MTTKRP/cross-Gram identities without forming the dense `n x n x n` tensor. The update remains the TensorLy 0.9.0 unregularized sequential unique solve.

Run from this directory with the bundled Python:

```text
python -m unittest discover -s tests -v
python run_validation.py
```

Evidence order:

- `outputs/tests_expected_failure.txt`: tests fail because the implementation does not exist;
- `outputs/tests_after_implementation.txt`: the same tests pass after implementation;
- `outputs/trajectories.csv`: per-sweep preregistered metrics;
- `outputs/terminal_runs.csv`: one final record per seed/configuration;
- `outputs/aggregate.csv` and `aggregate.md`: frozen aggregates;
- `outputs/run_log.txt`: execution progress and errors.

These files contain floating-point evidence only. A non-hit, success fraction, solver failure, or apparent finite-size transition is not a proof.
