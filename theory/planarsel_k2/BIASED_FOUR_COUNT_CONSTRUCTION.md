# H2 biased four-count construction audit

## Controlling result

H2 succeeds completely for the ordered `n=4` core with one fixed four-count
basis and a genuinely biased law.  It does not yet supply an arbitrary-`n`
template.

## 1. Quota law plus bias correction

A floor/ceiling quota law keeps each coordinate within one count of `np`, but
coordinatewise variance or negative correlation does not control the complete
target-centered `2x2` moment.  In particular, preserving `E q=p` is impossible
whenever a positive coordinate is below `1/(2n)`, by the inherited K1
obstruction.

The exact `n=4` solution therefore does not insist on quota.  Its basis

\[
(0,4,0),(1,1,2),(2,1,1),(3,1,0)
\]

contains the nonlocal count `(0,4,0)`.  Reallocating four exact weights makes
the entire centered moment equal to `M(p)/7`.  The mean is generally biased:

\[
\mathbb E q_1-u=-\frac{(u-1)(24u-7)}{7(8u-5)},\qquad
\mathbb E q_2-v=-\frac{v(24u-7)}{7(8u-5)}.
\]

Thus the operative correction is matrix-level moment matching, not separately
repairing two marginal variances.

## 2. Biased virtual half-population

For `r in Gamma_{2n}`, half-sampling has target-centered moment

\[
T_p(r)=\frac1{2n-1}M(r)+(r-p)(r-p)^T.
\]

A mixture of virtual populations would require

\[
\sum_jw_jT_p(r_j)\preceq\frac1{2n-1}M(p).
\]

Expanding a mixture shows why unbiased interpolation is insufficient.  If
`E r=p`, total covariance contributes a positive between-population matrix;
it cannot be discarded.  Allowing `E r!=p` changes the linear and quadratic
terms simultaneously, leaving a genuine semidefinite design problem.

The `n=4` direct certificate is valid without a virtual-population
representation.  No proof was obtained that four nearest virtual populations
cover even the complete core for every `n`, so H2 does not silently assume
that representation.

## 3. Direct count certificate

The direct formulation succeeds at `n=4`.  With `u=p_1,v=p_2`, its weights are
the four explicit rational functions in `CORE_N4_ATLAS.md`.  Exact expansion
gives

\[
\sum_jw_j(q_j-p)(q_j-p)^T=M(p)/7.
\]

The coefficient denominator never vanishes on the core, and all numerators
have certified signs.  The selector evaluates four losses and returns the
least one; runtime after sorting is constant and no SDP or policy oracle is
used.

## 4. Attempted arbitrary-n template

The most literal extrapolation keeps the vertical three-count column and the
extreme count:

\[
(0,n,0),(n-3,1,2),(n-2,1,1),(n-1,1,0).
\]

Solving the exact four moment equations gives the extreme-count coefficient

\[
w_0=
\frac{(2nu-1)(n^2u-2n+1)}
{(n-1)(2n-1)(2nu-n-1)}.
\]

This exposes the first exact failure of the `n=4` template.  At

\[
n=5,\qquad p=(9/20,2/5,3/20)\in\mathcal C_5,
\]

the formula gives `w_0=-1/24`.  Hence the one-cell basis cannot extend to
`n=5`, even though independent pointwise exact basis extraction finds other
valid certificates at that mass.  The failure is a basis-switching event, not
a counterexample to (CD).

At the displayed `n=5` mass, for example, the exact three-count law

\[
\alpha_{(0,2,3)}=11/216,\quad
\alpha_{(0,5,0)}=2/27,\quad
\alpha_{(2,2,1)}=7/8
\]

has centered moment exactly `M(p)/9`.  At `n=6`, similarly sparse pointwise
certificates exist at tested core masses.  These examples show feasibility at
isolated masses but do not certify a finite symbolic template or continuous
coverage.

## 5. H2 allocation verdict

- quota-bias mechanism: explains why unbiased/local correction is too narrow;
- virtual-half-population mechanism: remains a possible representation but no
  coverage theorem was obtained;
- direct-count mechanism: exactly closes the complete `n=4` core;
- arbitrary-`n` bridge: first naive template fails at `n=5`; a uniform finite
  switching rule remains unproved.

No constant, dimension, loss or quantifier was changed.

