# R6-P04 exact-rational validation

This package cross-checks the analytic scalar recurrence with Python `Fraction` arithmetic. It is not a proof and does not test the multi-feature lift.

- `tests/test_gate_recurrence.py`: test-first positive, no-crossing, exact-boundary and residual-output cases.
- `code/gate_recurrence.py`: minimal exact implementation written only after observing the missing-implementation test failure.
- `outputs/test_red.txt`: RED record.
- `outputs/test_green.txt`: final test record.
- `outputs/certificate.txt`: exact rational certificate for the corrected crossing instance and the frozen boundary tuple.

