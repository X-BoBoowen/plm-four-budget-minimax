# Frozen Normalization Interface Specification

Freeze time: `2026-08-23T16:28:23.0110761+08:00`.

Status: `FIRST FATAL GATE / UNRESOLVED AT FREEZE`.

The proof must establish the exact effective-domain identity for finite
vectors `a`:

\[
H_\mu(a)<\infty\quad\Longleftrightarrow\quad
P_{n,1}(Ta)=1.
\]

It must then certify all of the following without modifying the estimator:

1. `A_T={a:P_{n,1}(Ta)=1}` is nonempty exactly when the treatment vector is
   nonzero, and the all-zero case follows the frozen zero fallback.
2. A sample-Borel pivot is chosen; naive enumeration of
   `Q^n intersect A_T` is explicitly forbidden.
3. Rational enumeration of the nonpivot coordinates induces a countable
   dense subset of the real hyperplane and preserves exact normalization.
4. The extended objective is Borel, its constrained infimum is finite on the
   nonzero-treatment samples, and the enumerated infimum equals the true
   constrained infimum.
5. The first-within-`tau_n` index is Borel even when the true infimum is not
   attained.
6. Coercivity or an equivalent argument controls the unbounded feasible set.
7. On the registered proof-good event, the zero/optimization fallback cannot
   fire.

Failure of any item terminates K2 before expected-risk assembly.

