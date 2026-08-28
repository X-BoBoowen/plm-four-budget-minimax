# F1 validation

CPU-only exact rational validation for the frozen F1 probe.  Tests were written
before implementation.  The initial bundled-Python RED run failed five tests
because `code/probe.py` did not exist.  A later signature audit added a sixth
test, which failed because fixed gates were not sample-specific; the
implementation was corrected before result generation.

Final command:

```
python -m unittest validation/curriculum_d0/F1/tests/test_probe.py
```

Final status: 6 tests passed.  `Fraction` is authoritative; float comparison is
only a consistency check.  Finite runs enumerate only the declared datasets and
do not certify continuous regions.

