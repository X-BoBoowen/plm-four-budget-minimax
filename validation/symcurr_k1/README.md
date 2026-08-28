# SYMCURR-K1 validation record

All K1 implementations were preceded by failing contract tests.  The initial
K1 RED run failed `16/16` because the corresponding modules did not yet exist;
the implemented suite then passed.  Later interval-transverse contracts were
again observed failing before implementation and passing afterward.

The code uses `fractions.Fraction` for exact finite arithmetic and an outward
set-enclosure algebra over rational interval endpoints.  Floating-point values
in the reports are decimal renderings of rational enclosures, not the basis of
any theorem.

## Modules

- `geometry.py`: positive-proportional coordinates, exact SGD, contribution
  vectors, quotient basis, and Jordan audit;
- `certificates.py`: exact residual, Jury, and open-box contracts;
- `rescore.py`: frozen grammar and quotient-rescoring records;
- `interval_certification.py`: rational interval propagation, Krawczyk
  inclusion, characteristic polynomials, and Schur recursion;
- `native_control.py`: matched native/fixed-gate and permutation-invariant
  contribution audits.

## Evidence boundary

The Krawczyk certificate proves one unique base-cycle root in the displayed
box.  Exact geometry then lifts it to a positive-proportional periodic family.
The Schur certificate proves base contraction and quotient contraction at the
symmetric family member.  No code or report certifies a full-dimensional
forward-invariant tube or a native gate-specialization lift.

Exact-rational executions with more than two epochs caused denominator growth
large enough to exceed practical reporting/runtime limits.  Those terminated
runs are solver/runtime events and carry zero mathematical evidence.

