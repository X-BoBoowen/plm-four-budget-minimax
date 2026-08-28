# T1--T6 Theorem Novelty Decomposition

The classifications below apply only to the frozen statements. Correctness and
novelty credit are deliberately separated.

## T1 — `KNOWN / DIRECT`

T1 is the vector conditional-expectation Pythagoras/bias--variance identity.
The refinement formula is the same identity for nested sigma-fields. Chen et
al.'s phi-balancing supplies the native population potential, while choosing
Euclidean phi makes the displayed Jensen gap elementary. It receives no
theorem novelty credit.

## T2 — `KNOWN / DIRECT`

For fixed `K`, T2 is multi-output ridge regression with Gram
`K^T Sigma K` and penalty `mu/2`. Differentiation gives the unique optimizer;
substitution gives the profiled loss. The contrast property follows from
`K1=0`. It receives no theorem novelty credit.

## T3 — `STANDARD COROLLARY`

After `W=AK^T` and `B=V^{1/2}K`, the factor regularizer is the classical
Frobenius variational formula for
`sqrt(2mu lambda)||W V^{1/2}||_*`. The zero solution is the standard
trace-norm KKT/polar condition. Its square is exactly
`lambda>=(2/mu)rho(M,V)`.

The singular branch is the quotient/polar extension; rank and simplex transfer
use a relaxation for sufficiency and an interior rank-one witness for
necessity. Equality strictness comes from the positive-definite quadratic in
`W`. The `q(E-1)` count is a tensor-product Hessian multiplicity. These are
careful and correct, but no new central lemma remains.

## T4 — `STANDARD COROLLARY`

T4 is the scalar instance of T2/T3, with a one-dimensional closed-form
regularization path. It is a valuable normalization test and earns no separate
contribution credit.

## T5 — `STANDARD MATHEMATICS WITH NEW ML INTERPRETATION`

The rational pair is exact and usefully shows that the generalized spectrum
does not determine which constrained nonzero minimizer is interior or on a
simplex facet. Mathematically, the pair changes only the radial extent of a
factor-feasible polytope while keeping the profiled scalar objective fixed.
Constrained factorization, projective/atomic gauges, and NMF already make
dependence on the feasible set standard. T5 does not identify a necessary and
sufficient multi-expert controlling quantity.

## T6 — `STANDARD COROLLARY`

Nested conditioning gives `V_T succeq V_S`; monotonicity of the generalized
Rayleigh quotient then gives the threshold order in one line. The MoE reading
is useful design interpretation but does not independently clear a theorem
bar.

## Non-accumulation rule

No field-distinct theorem remains among T1--T6. Six correct low-credit results
cannot be added to manufacture novelty. The combined hierarchy is coherent,
but its headline mechanism is standard and its limitation theorem is below a
characterization bar.

