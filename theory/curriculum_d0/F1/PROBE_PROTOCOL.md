# F1 probe protocol

Status: frozen before execution. Runtime ceiling: 180 seconds, CPU only.

1. Derive the simultaneous exact sample map and the exact difference of two
   orders inside a common cell.
2. Define the gate-event residual by an explicit equality, not prose.
3. Try to construct the frozen matched-standard witness symbolically, then over
   a predeclared finite rational family only as a falsifier aid.
4. Attack the decomposition as tautological branch-map bookkeeping.

Tests precede code: known active update; known zero-gate no-update; exact gate
equality under derivative-zero; Fraction/float agreement; residual report; and
permutation reversal.  Coverage cases are `(d,m,n,epochs)` = `(1,1,2,1)`,
`(1,2,3,2)`, `(2,3,4,2)`, including identical/nonidentical neurons,
zero/nonzero bias, separable/nonseparable labels, and LR immediately below/at/
above a certified gate equality.  Finite enumeration is reported only as
`CERTIFIED FINITE` over its displayed list.

Positive terminal: exact matched witness plus function-level consequence.
Negative terminal: exact standard reduction or counterexample.  Search non-hit
is `NON-HIT — ZERO EVIDENCE`.

