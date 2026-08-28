# Cyclic-shift obstruction

**Evidence: EXACT PROOF.**

## Epoch maps and phase shift

Let `C=(i_1,...,i_n)`, let `R(C)=(i_2,...,i_n,i_1)`, and put

\[
H=F_{i_1},\qquad G=F_{i_n}\circ\cdots\circ F_{i_2}.
\]

Then

\[
E_C=G\circ H,\qquad E_{R(C)}=H\circ G.
\]

If `H` is a local diffeomorphism on neighborhoods containing a strict-gate
orbit and its first phase point, then

\[
E_{R(C)}=H\circ E_C\circ H^{-1}.
\]

Thus `q` fixed by `E_C` corresponds to `H(q)` fixed by `E_R`; period-`p`
epoch orbits and their local basins correspond the same way.  Symmetry is
preserved because every native sample map is neuron-permutation equivariant.

## Spectrum without invertibility

Along the corresponding strict-gate within-epoch orbit, write
`A_t=DF_{i_t}(q_{t-1})`.  The two monodromies are cyclic products

\[
A_n\cdots A_1,\qquad A_1A_n\cdots A_2.
\]

For square matrices, Sylvester's determinant identity gives the same
characteristic polynomial for `AB` and `BA`; repeated cyclic rotation gives
the same conclusion here.  Hence corresponding phase-shifted periodic orbits
have identical monodromy spectra even when an individual factor is singular.
Local invertibility is needed for basin conjugacy, not for this spectral fact.

## Four distinct claims

1. Starting both forcing phases from the *same numerical parameter* can give
   different finite transients because the conjugate initial point is `H(q)`,
   not `q`.
2. The within-epoch phase-shifted points belong to one corresponding periodic
   solution.
3. Their monodromy spectra are identical as above.
4. With local diffeomorphism, their basins are phase images.  A common
   unshifted initialization set need not be pointwise invariant under `H`, but
   this is placement relative to conjugate basins, not a different attractor
   class created by sample order.

## Consequence for n=2 and D0-F3

The only two permutations of two samples, `AB` and `BA`, are cyclic rotations.
They are therefore forbidden as a positive long-run comparison in the frozen
grammar.  The D0-F3 `ABAB/BABA` matrices were computed for two finite epochs
from the same unshifted initial parameter, not at corresponding points of an
already certified periodic orbit.  Their different finite products and exact
Sturm spectra establish transient transverse order sensitivity only.  They do
not certify a strict-gate periodic return, phase-corresponding monodromy,
complete tangent stability, an open basin, or functional specialization.

**Obstruction verdict:** D0-F3 cannot be promoted into the K0 asymptotic
theorem.  The first legal comparison is the two noncyclic classes represented
by `ABC` and `ACB` at `n=3`.

