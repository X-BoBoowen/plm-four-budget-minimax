# Line-by-line proof audit

## Dependency order

1. `p_n` is invariant under light-coordinate permutations.
2. Primal averaging preserves Loewner feasibility.
3. Dual averaging raises or preserves the min-count loss.
4. Compression to `mathbf1^perp` leaves only the orthogonal `A,B` modes.
5. Direct projections produce the `(s,h)` formula.
6. Integer nonnegativity gives `h>=s`; `u_n>=0` selects `h=s`.
7. The `(1,2)` active equations and trace normalization give `u,v,c`.
8. The two orbit moments give `x_1,x_2` and exact primal matching.
9. Candidate substitution factors every residual and the strict gap.
10. PSD Gram realization converts the categorical dual to a native dataset
    lower bound in dimension `n`.

No step uses a numerical non-hit or an unproved min/max exchange.

## Boundary and sign audit

- `D_n>0`: positive at four and strictly increasing.
- `0<a_n<1/n` and `b_n>0`: both reduce to
  `5n^2-5n-8>0`.
- `x_2>0`: visibly factored.
- `x_1>0`: positive at four; forward difference of its numerator is
  `4n(25n^2-46)>0`.
- `u_n,v_n,c_n>0`: factored numerators; the numerator of `c_n` is positive
  at four and has increment `(5n-3)(15n+16)>0`.
- every orbit: Equation (8), with equality only at one and two.
- strict gap: positive factorization in `RESULT.md`.

## Independent evidence

The primary implementation evaluates the reduced formulas with
`fractions.Fraction`.  A separate module does not import those formulas for
projections: it builds rational coordinate vectors, projects them directly,
and recomputes the mass and orbit eigenvalues.  Both agree for every integer
`4<=n<=256`.  Tests were observed failing before each implementation.

## Most likely failure points if the theorem were wrong

1. Confusing the average dual loss with the loss at an averaged count.
2. Forgetting the multiplicity `n-1` in `tr(P_AM)`.
3. Using `h=s` without count integrality or without `u>=0`.
4. Treating only the dual lower bound as an exact categorical point value.
5. Forgetting that a probability-vector result must be realized by a finite
   multiset and a rank-`n` Gram.

Each is separately checked in the displayed derivations, regression tests,
and independent replay.

## Claim boundary

The audited conclusion is an exact infinite lower family and an exact SDP
value at its selected masses.  It is not a proof of the global optimum
`F(n,n)`, a full critical-dimension theorem, or publication-grade novelty.
