# Source Proof Gap and R2 Independent-Proof Boundary

## Public package finding

The TAME v1 text immediately before Theorem 3.1 says that the full error with
explicit `lambda` dependence appears in “the proof.” The public proof section
is nevertheless titled `Proof of Theorem 2.1`; its notation is expressly
introduced only for that theorem. It proves two same-reference-class cases
and never states or proves generic Theorem 3.1 for arbitrary initial estimates
and a separately chosen `G0`.

Theorem 3.1 itself states only

\[
\lambda\asymp(\delta^{stoc}/\delta)^2,
\]

without an executable interval or the promised full lambda-dependent bound.

## What the available proof does provide

Section 5 contains detailed ingredients relevant to an independent restricted
proof:

1. oracle O and R comparison vectors;
2. lower-semicontinuity/coercivity and finite objectives;
3. empirical moment-calibration bounds;
4. edited-weight distance bounds with a `delta_stoc/sqrt(lambda)` term;
5. O normalization and R denominator concentration;
6. conditional mean-zero decompositions;
7. high-probability control under HCS events.

These ingredients are evidence and a proof template, but do not automatically
cover R2's separate classes, public upper error radii, approximate minimizers,
or expected-risk/minimax lift.

## R2 boundary

Layer S may cite Theorem 3.1. Layer I must restate and verify every ingredient
needed for the frozen O and R cells, including the effect of `n^-8` objective
tolerance and the source-compatible optimization convention. If this is not
closed, Terminal A is forbidden even though the statement-level rate
reduction is valid.

## Collision disposition

The source states the generic O/R oracle result, so R2 claims no novelty for
the oracle mechanism. The scientific object under audit is the global
four-budget minimax characterization and its complete finite-sample reduction,
not authorship of TAME. No direct source statement gives that full R2 theorem.
