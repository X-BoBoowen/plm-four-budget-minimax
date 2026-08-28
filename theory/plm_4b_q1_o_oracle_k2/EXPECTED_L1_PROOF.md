# Expected-L1 Proof

Status: `PROVED FROM THE ACTUAL O ALL-z TAIL`.

The all-`z` theorem holds for `1<=z<=c_On`.  Integrate the corresponding
layer-cake bound from `z=1` to `c_On`; for each monomial use

\[
\int_0^\infty z^{p-1}e^{-z}\,dz=\Gamma(p).
\]

The interval below the `z=1` threshold is covered by
`R_0^O+R_1^O`.  Above `c_On`, clipping bounds absolute loss by `6`, so the
uncovered contribution is at most `6K_Oe^{-c_On}`.  The all-zero-treatment
fallback has the same exponentially small form.

If `c_On<1`, clipping gives risk at most `6`, while
`q>=sqrt(c_O)`; enlarging only the tuple-dependent theorem constant gives
`6<=6q/sqrt(c_O)`.  Thus no small-sample gap is hidden in the tail range.

The termwise integration and `RATE_ABSORPTION_PROOF.md` give

\[
\mathbb E_P|\widehat\beta_O-\beta_0|
\le C\{q+ay+x^2\}
\tag{1}
\]

for every legal law in every frozen O-safe M1 pair.  All constants are
uniform over the pair and law and depend only on the frozen regularity tuple.
Taking both suprema preserves (1):

\[
\boxed{
\sup_{\Gamma\in\mathfrak C_{\mathrm{M1}}^{O\text{-safe}}}
\sup_{P\in\mathcal P(\Gamma)}
\mathbb E_P|\widehat\beta_{O,\Gamma}-\beta(P)|
\le C\{n^{-1/2}+a(b+t)+(a+s)^2\}.}
\tag{2}
\]

The proof adds no rate, assumption, tuning, oracle input, or optimizer-
attainment condition.

