> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# ALS-HADAMARD-K1-R1 correction Reviewer-2 report

## Governance verdict

The previous terminal 7 is rejected. The protocol's C4/C5 split materially
weakened the controlling PI positive-stability gate. A preregistered but
unauthorized weakening is still a governance error.

## Independent-linearization verdict

The exact base-point Jacobian result survives. The correction implementation
uses a genuinely different computational route: raw CP monomial derivatives,
an integer-scaled Hessian, and differentiated block normal equations. It does
not import or call the previous update-map derivative.

The decisive structural reason for idempotence is not generic Gauss--Seidel
theory. It is the conjunction of:

1. the local `P` differential being a bijection onto every all-in-one-block
   tensor cell; and
2. support-changing mode derivatives occupying mutually disjoint oriented
   tensor cells.

This explains why one sweep projects onto the explicit fixed-graph tangent.

## Adversarial attacks

### Matching dimensions without set equality

Rejected as an attack. The tangent vectors have unique in-block `Q/R` pivots,
and the complement has all `P` and off-block `Q/R` pivots. The exact direct-sum
basis establishes set equality and exhausts all 1536 coordinates.

### Hidden multiblock overlap

Rejected at first order. A coordinate containing exactly two indices in block
`u` identifies both the source block and mode orientation. A different block
cannot generate the same cell.

### Joint missing-support perturbation

Rejected as a missing linear term. First derivatives vary only one factor;
the three mode contributions remain in distinct cells. The exact joint vector
is killed. Higher-order behavior is outside this linear certificate.

### Wrong update order

No discrepancy found. All old `P` basis vectors are killed because `P` is
overwritten first; in-block `Q/R` coordinates are retained with compensating
`P`. This order signature is exact.

### Hessian positivity incorrectly substituted for dynamics

The correction avoids this error. It uses Hessian blocks only inside the
three differentiated first-order equations. Positive semidefiniteness alone
is assigned no dynamical conclusion.

### Exact finite certificate overclaiming all dimensions

The `b=4,L=4` computation is only a finite exact audit. The all-`b` claim rests
on the separate analytic block-cell decomposition. The finite certificate
does not establish a nonlinear or random-model theorem.

## Remaining fatal gap

No explicit forward-invariant tube, all-path sequential-Gram certificate,
scale-invariant quotient contraction, rate/radius, tangential-drift control,
or positive objective separation has been proved. The linear projection may
be strongly oblique, so these obligations cannot be treated as cosmetic.

## Credit and terminal recommendation

Retain the exact fixed construction, local fixed graph, and independently
verified base-point spectrum. Withdraw all positive stability and structural-
signal language under the controlling PI bar. Assign zero scientific
allocation, Idea, Program, and paper credit, and use the mandated terminal-4
reclassification. No K1B is authorized by this audit.
