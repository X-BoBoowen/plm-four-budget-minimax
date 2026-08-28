# DIMSEL-K0 proof audit

## Implication chain

1. **Arbitrary support to four atoms.**  Source Proposition 2 preserves the
   mean, selects original atoms and does not increase variance.  Because the
   selectable triple set shrinks, the minimum numerator does not decrease.
   Therefore the reduced ratio is at least the original ratio.  Direction:
   checked.
2. **Geometry to Gram form.**  Translation cancels in mean error.  The edge
   matrix gives `G=A^T A>=0`; categorical variance expands to `tr(GM)`.
   Affine dependence becomes singular `G`, not a missing case.  Checked.
3. **Interior minimax.**  `M>0`; congruence maps normalized `G` bijectively to
   density matrices.  Both domains are compact convex and the payoff is
   bilinear.  Max/min exchange and the top-eigenvalue identity are exact.
   Checked independently against primal/dual SDP forms.
4. **CD4 to scalar selector.**  If `E A_Q=M/5`, then for every `G>=0` the
   average scalar loss is `tr(GM)/5`, so one support count has no larger loss.
   This uses neither a trace-only PSD inference nor coordinatewise variance.
   Checked.
5. **Chart coverage.**  Ordering is WLOG.  `p_0>=4/9`; or `p_0<4/9` and
   `p_2>=1/6`; or `p_0<4/9` and `p_2<1/6`.  These are exhaustive.  Each
   chart's weights are nonnegative under exactly its stated inequalities and
   sum to one.  Checked symbolically and by exact regression tests.
6. **Moment identity.**  Each chart has all six independent entries equal to
   those of `M/5`; the rational replay checks all nine residual entries as
   zero.  The target is `p`, not the law's own mean.  Checked.
7. **Faces.**  Absent categories are deleted.  The previous `F(2,3)=6/5`
   theorem and one-dimensional theorem cover every proper face.  No illegal
   count survives.  Checked.
8. **Lower bound.**  The asymmetric rational `p` is interior, its rational
   Gram is positive definite, all 20 losses are listed, and the minimum is
   exactly one fifth of positive variance.  Hence `sup R_3>=1/5`.  Checked.
9. **Combine.**  Steps 1--7 give `sup R_3<=1/5`; step 8 gives equality;
   therefore `F(3,3)=6/5`.  Checked.

## Independent interpretations

- **Minimax interpretation:** CD4 is the exact dual of the worst PSD geometry,
  so the certificate controls every tetrahedral shape at once.
- **Dimension-lift interpretation:** the split chart follows from conditional
  binomial splitting; its extra conditional variance exactly matches one
  fifth of the covariance increment.  This independently explains the
  off-diagonal cancellations.
- **Dominant-category interpretation:** the arbitrary-`d,n` one-move law
  exposes the origin of `2n-1` outside this single cell.

## Exact replay and numerical red team

- Exact Fraction tests enumerate the 20 count vectors, verify all chart
  moments, all four lower families, PSD rational witnesses and affine moment
  dimension six.
- The denominator-36 grid is a regression test only.
- The floating SDP falsifier reports status, alpha sum, minimum alpha and PSD
  residual separately.  Twelve invalid records and three raw overshoots are
  classified as solver failure, not infeasibility or counterexamples.
- No strict counterexample was promoted.  This non-hit is not used in the
  proof.

## Most likely failure points if the theorem were wrong

1. A sign condition in the balanced seven-count chart.
2. Confusing target-centred second moment with covariance.
3. Reversing the source-reduction ratio direction.
4. Retaining counts that use a zero-mass category.

Each has a separate displayed argument and an exact test.  The remaining
external dependency is the governing source's Proposition 2 itself.

## Evidence grades

- **Exact:** formulation, minimax equivalence, three chart laws, category
  splitting lemma, all lower witnesses, `F(3,3)=6/5`.
- **Certified interval:** none needed.
- **Heuristic:** floating SDP active-set/falsifier records.
- **No implication:** random/grid non-hit, solver failures, search non-hit.

## Scope audit

The exact cell and two reusable lemmas support a dimension-stability signal.
They do not prove LD, establish novelty, clear the ICLR paper bar, authorize a
DIMSEL-K1, or reopen PLANARSEL-H2.

