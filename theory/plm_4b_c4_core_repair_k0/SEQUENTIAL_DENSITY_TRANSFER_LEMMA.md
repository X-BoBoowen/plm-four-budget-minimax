# Sequential-density transfer lemma

Status: proved and selected as representation repair R1.  This file specifies
the corrected access condition; it does not edit Candidate-C4 or Master-R6.

## Lemma

Let \((\mathcal X,\mathcal A)\) be measurable, let
\(\mathcal G\) be a class of measurable real functions with common pointwise
envelope \(B_{\mathcal G}<\infty\), and let
\(R=\{g_j:j\in\mathbb N\}\subset\mathcal G\) have measurable evaluations.
Assume:

> For every \(g\in\mathcal G\), there exists a sequence of indices
> \(j_k=j_k(g)\) such that \(g_{j_k}(x)\to g(x)\) for every
> \(x\in\mathcal X\).

Then the following hold.

1. For every probability \(P_X\),
   \(\|g_{j_k}-g\|_{L_2(P_X)}\to0\).
2. For every finite covariate sample \(x_{1:n}\), every bounded response or
   treatment vector, and every bounded scalar coefficient, every empirical
   objective continuous in the finite evaluation vector
   \((g(x_1),\ldots,g(x_n))\) converges along \(g_{j_k}\).  This includes the
   squared-loss fit objectives and the calibration expression
   \(|P_n(fa)|-P_nf^2\).
3. For every \(B_0\)-bounded truth \(f\),
   \[
   \inf_{j\in\mathbb N}\|g_j-f\|_2
   =\inf_{g\in\mathcal G}\|g-f\|_2.
   \]
4. The first represented index whose empirical objective is within
   \(\tau>0\) of the countable infimum is a Borel index, and the selected
   fitted function is Borel measurable.

## Proof

For item 1, pointwise convergence gives
\(|g_{j_k}-g|^2\to0\), while the common envelope gives the integrable
dominator \(4B_{\mathcal G}^2\).  Dominated convergence proves the
\(L_2(P_X)\) assertion.

For item 2, convergence holds at each of the finitely many sample points.
Every stated objective is a finite composition of addition, multiplication,
absolute value, squaring, and averaging, hence is continuous in that finite
evaluation vector.  The empirical objectives therefore converge term by
term.  No probabilistic limit or uniform convergence is used.  If
\(f=g-g'\in\Delta\mathcal G\), pair pointwise-convergent representing
sequences for \(g\) and \(g'\); their differences give the same conclusion
for the represented difference core.  Consequently the empirical supremum
in (B.10) is unchanged when evaluated on that countable core.

For item 3, \(R\subset\mathcal G\) gives the “greater than or equal”
inequality.  Given any \(g\in\mathcal G\), item 1 and the triangle inequality
give \(\|g_{j_k}-f\|_2\to\|g-f\|_2\).  Thus the represented infimum is no
larger than \(\|g-f\|_2\); infimizing over \(g\) gives the reverse
inequality.

For item 4, write the countable empirical objectives as Borel functions
\(L_j(D)\).  The pointwise infimum \(L_*(D)=\inf_jL_j(D)\) is Borel.  Define

\[
 J(D)=\min\{j:L_j(D)\le L_*(D)+\tau\}.
\]

The set is nonempty by the definition of an infimum.  For each \(k\), the
event \(\{J=k\}\) is a finite intersection of Borel comparisons for indices
below \(k\) and one Borel comparison at \(k\).  Hence \(J\) is a measurable
integer-valued map, and \((D,x)\mapsto g_{J(D)}(x)\) is measurable by the
countable evaluation interface.

## Transfer into (B.7) and (B.9)

If the full-class approximation budget for \(\pi_0\) is \(b\), item 3 gives,
for every \(\eta>0\), a represented deterministic comparator
\(g_\pi\) with \(\|g_\pi-\pi_0\|_2\le b+\eta\).  This is the comparator used
in (B.6)--(B.7).  The same argument gives the represented
\(g^\circ\) required at lines 274--278 for (B.9).  The learner uses neither
comparator; it uses only the countable empirical infimum.  Thus the existing
basic inequalities, countable process classes, and measurability argument
remain intact once the interface premise is corrected.  The paired-sequence
argument above also closes the later calibration suprema over
\(\Delta\mathcal G_\mu\) and \(\Delta\mathcal G_\pi\).

## Assumption ledger

| Assumption | Use |
|---|---|
| Common finite envelope | Dominates the population squared difference and keeps empirical objectives finite. |
| Per-element sequential pointwise approximation | Supplies the sequence absent from product-topology density. |
| Countable represented set | Measurable infimum and first-within-tolerance selection. |
| Measurable evaluations | Borel fitted rule. |
| Truth boundedness | Keeps approximation objectives in the printed envelope; not needed for convergence of two represented functions. |

This condition is stronger than product-topology density but weaker than
smoothness, convexity, parametric structure, attainment, or an optimization
oracle.  It is natural for explicitly encoded sieves, finite/parametric
dictionaries with rational cores, and standard separable approximation
families.  It excludes classes whose only relation to the code is a
nonsequential product closure, which the learner could not exploit through
the printed countable optimization interface anyway.

All lower public classes are finite or singleton and may take the class
itself as the representation.  They satisfy the new condition trivially, so
R1 changes neither lower laws nor their complexity certificates.

## Why R2 is not selected

A full-class proof comparator \(g^*\) is not a feasible competitor in the
empirical minimization over \(R\).  The basic inequality
\(L_n(\widehat g)\le L_n(g^*)+\tau\) is therefore unavailable.  Shifting the
fitted countable class by \(g^*\) makes the learner depend on a
distribution-specific, explicitly unavailable object.  Replacing it by a
preliminary random shift leaves a countable conditional class but supplies no
population approximation to \(g^*\).  Any valid R2 completion must add an
\(L_2\) or empirical approximation premise equivalent in substance to the
missing transfer.  It does not avoid the defect under the printed assumptions.

## Counterexample boundary

The class in POINTWISE_DENSITY_COUNTEREXAMPLE.md satisfies bounded
product-topology density but violates this lemma's sequential premise and its
conclusion.  It is therefore the exact negative boundary, not evidence that
R1 itself is too weak.

Conclusion: R1 is certified as the unique controlling representation repair.
