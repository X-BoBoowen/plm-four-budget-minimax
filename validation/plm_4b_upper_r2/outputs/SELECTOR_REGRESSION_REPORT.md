# Selector Regression Output

Run date: `2026-08-14`.

```text
EXACT_GRID_POINTS=6561
REDUNDANCY_AND_SELECTOR=PASS
R1_ROUTE=O
R1_LAMBDA_POSITIVE=True
......
----------------------------------------------------------------------
Ran 6 tests in 0.102s

OK
```

The grid uses exact `Fraction` arithmetic for `V`, `W`, and selector scores.
Floating-point evaluation is used only for the logarithmic radius and frozen
branch threshold. These checks are regression/falsification evidence, not a
probability or oracle-inequality proof.

