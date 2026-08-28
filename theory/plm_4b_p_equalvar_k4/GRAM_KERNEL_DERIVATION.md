# Gram/Kernel Derivation Status

The full three-point fuzzy-mixture Gram program was stopped by fatal gate 3 before label masses existed. Reusing the old binary kernel would be invalid because the three-point probabilities contain `m^2`.

For completeness, the explicit boundary counterexample law has one public component. Taking it as its own reference `Q`, the complete one-observation Gram matrix is the `1 x 1` matrix

```text
G=[sum_z p(z)^2/q(z)]=[sum_z p(z)]=[1].
```

Its `N`-fold entrywise power is again `[1]`. This verifies normalization of the counterexample but supplies no fuzzy lower certificate and is not represented as one.

The decisive kernel at the compatible boundary is instead the deterministic implication

```text
|u|<=B0 and E[u^2|X]=B0^2
 -> u in {-B0,+B0} equiprobably
 -> pi=0
 -> beta=E[TY]/B0^2.
```

No `m^2` term is discarded; the boundary makes nonzero `m` impossible.

