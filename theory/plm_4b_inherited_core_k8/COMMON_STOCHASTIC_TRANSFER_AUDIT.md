# Common-Stochastic Transfer Audit

## Statement-level match

Theorem A.1 explicitly contains `M=(s\wedge t)^2` and says its lower bounds
use L-infinity balls and sparse linear models.

## Missing mathematical interface

The statement does not reveal whether the `M` term uses:

- the same basis/dictionary for both nuisance classes;
- two fuzzy mixtures or another testing family;
- one public pair chosen before the label;
- fixed versus label-dependent treatment residual noise;
- dimensions and sparsities producing the exact declared `s,t`;
- exact all-radii localized complexities rather than order-wise critical
  radii in a different normalization;
- finite classes, countable rational codings, clipping, and Borel empirical
  objectives required by M1.

The paper's Proposition 3.1 is one-nuisance: the other nuisance is
unrestricted. Its public statement cannot be combined by symmetry to infer a
common two-nuisance `min(s,t)^2` hard pair. Addition or minimum of two separate
lower experiments does not construct one experiment with the required term.

## Verdict

`SOURCE STATEMENT ONLY — HARD PAIR NOT RECOVERED`.

Certified common-stochastic lower count remains `0`.

