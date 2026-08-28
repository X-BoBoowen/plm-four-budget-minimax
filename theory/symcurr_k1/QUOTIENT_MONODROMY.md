# Quotient monodromy and Jordan audit

Let `M` be a full standard-representation return block at a strict symmetric
periodic base point and suppose `Mq=q`.  Choose any complement whose first
basis vector is `q`.  In that basis,

\[
S^{-1}MS=\begin{pmatrix}1&\beta\\0&Q\end{pmatrix}.
\]

The lower-left zero follows from invariance of `span{q}`.  The induced map on
`R^p/span{q}` is `Q`.  The row `beta` is retained: normal perturbations may
shift the tangent leaf even when their quotient classes contract.  Quotient
stability does not assert convergence to the equal-neuron point.

The factor `(t-1)` may be removed from the characteristic polynomial only
after the analytic identity `Mq=q`.  If `1` is not an eigenvalue of `Q`, the
full unit eigenvalue has algebraic and geometric multiplicity one, is
semisimple, and supports no Jordan chain.  If `Q` retains a unit eigenvalue,
the algebraic/geometric multiplicities and generalized eigenspace must instead
be computed directly.

For the certified `ACB` root, the interval quotient polynomial satisfies
`Q_poly(1)>0` and is strictly Schur stable.  Thus the unit multiplier is simple
and semisimple at that exact root.  The nonzero coupling `beta` seen in the
floating candidate is not discarded; it is compatible with contraction toward
a leaf-dependent orbit.

**Verdict:** the quotient is well defined and the certified root has no normal
Jordan drift.  This is `EXACT PROOF` plus `CERTIFIED ALGEBRAIC / INTERVAL` for
the particular root.

