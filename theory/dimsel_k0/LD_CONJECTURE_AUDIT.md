# Audit of the low-dimensional conjecture

The round proves only `F(3,3)=6/5`.  It does not prove

\[
 F(d,n)=\frac{2n}{2n-1}\quad(d\le n). \tag{LD}
\]

## What generalizes

1. **Dominant-category certificate.**  For arbitrary denominator `n` and any
   number of categories, the all-dominant count plus the single-move counts
   has exact target-centred moment `M/(2n-1)` whenever
   `p_0>=(n-1)^2/n^2`.  The constant `2n-1` is the algebraic normalization
   left after mixing an `n`-fold repeated atom with `n-1` copies plus one
   moved copy.
2. **Category splitting.**  A certificate can lift from `m` to `m+1`
   categories if the split category has the exact first moment required to
   make conditional binomial noise equal the categorical covariance
   increment.  This identifies a concrete dimension mechanism and explains
   why the split chart is not planar casework under another name.
3. **Minimax/CD formulation.**  The equivalence extends verbatim to
   `d+1` categories and denominator `n`, with `Sym_d` certificates.

## What does not yet generalize

The balanced seven-count chart is tied to four categories and denominator
three.  The category-splitting lemma requires a nonautomatic marginal
identity; repeated splitting may fail to preserve it.  There is no induction
covering every ordered `(d+1)`-mass vector, and no proof that the necessary
certificate support can be controlled uniformly in `d,n`.

## Dimension threshold interpretation

At `d<=n`, there are at least as many selected occurrences as edge
directions, making category splitting and one-move correction plausible.  In
high dimension the source lower construction can place too many nearly
independent directions for `n` equal-weight choices, and the sharp excess
approaches `1/n` rather than `1/(2n-1)`.  The K0 result locates the first
previously unknown diagonal cell on the low-dimensional side but does not
identify the full transition.

## Reverse-theorem verdict

The result is more than an isolated table cell because two lemmas state
dimension-independent operations.  It is less than a paper-level law because
the remaining single main theorem is still an all-`d<=n` certificate or a
sharp boundary showing exactly when category splitting can be iterated.
No novelty, Idea, Program, abstract or paper claim follows automatically.

