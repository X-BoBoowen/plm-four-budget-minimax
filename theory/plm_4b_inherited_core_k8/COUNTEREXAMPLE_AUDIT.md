# K8 Logical Falsifier and Counterexample Audit

K8 does not construct a new statistical hard-family counterexample. It does
apply exact logical falsifiers to the proposed direct-transfer inference.

## Falsifier 1 — restricted supremum

For sets `A subset B`, a bound
\[
\sup_{x\in B} f(x)\ge L
\]
does not imply
\[
\sup_{x\in A} f(x)\ge L.
\]
Theorem A.1 takes a supremum over its full class/variance universe. Q1/M1 at a
fixed strict-interior rho restricts that universe. Without a witness in the
restricted set, direct transfer commits exactly this invalid implication.

## Falsifier 2 — variance union versus singleton

A lower produced by alternatives whose variances differ can hold over the
union `{v>=1/3}` while disappearing after restriction to any particular
variance. The theorem statement permits this logical possibility because it
does not expose label variances. Therefore it cannot certify the current
equal-variance submodel.

## Falsifier 3 — theorem-level rate versus class membership

The name “sparse linear model” does not imply the exact current all-radii
bound or M1 representation. Two sparse families with the same informal rate
can differ by normalization, envelope, coefficient coding, or budget
endpoint. Hence an order-rate description is not a membership certificate.

## Search and computation status

All falsifiers are analytic. No solver or search non-hit is used as a theorem.
The absence of a new counterexample does not support transfer. The source
theorem itself is not refuted; only the current inference from its statement
to a restricted-model proof is refuted.

