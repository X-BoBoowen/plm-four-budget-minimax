> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# DIMTRANS-K0 adversarial Reviewer-2 audit

## Reject-level attacks

1. **"The symmetric Gram is an ansatz."**  Rejected mathematically: group
   averaging preserves normalization and raises the minimum loss; compression
   to `1^perp` has exactly the `A,B` blocks.
2. **"Checking binary light counts misses repeated light categories."**
   Rejected: `h-s=sum k_i(k_i-1)>=0`, and `u_n>0`, so repetitions can only
   raise loss at fixed `s`.
3. **"A dual witness is not an exact point value."**  Rejected: the explicit
   two-orbit law has `S=c_nM` on both nonzero irreducible modes.
4. **"Finite rational checks are being sold as an infinite theorem."**
   Rejected: the checks are falsifiers only.  General positivity follows from
   factored polynomials and monotone forward differences.
5. **"This lower bound is already Tinarrage's simplex covering theorem."**
   Not established.  Tinarrage uses enclosing-ball normalization; DIMTRANS
   uses the mass-dependent covariance `M(p)`, singular near the simplex
   boundary.  No uniform conversion supplies this family.
6. **"The dataset may require nonnative or irrational weights."**  Rejected:
   all masses are rational, the Gram has rank `n`, and finite multiplicities
   realize the distribution.  Selection remains repeated and equal-weight.
7. **"You proved `F(n,n)` exactly."**  False and forbidden.  The result is
   only `F(n,n)>=1+c_n` plus an exact categorical SDP value at the chosen
   mass.
8. **"The phase transition is only a lower-bound artifact."**  The strict
   `n>=4` side is exact, but the paper story relies on inherited equality for
   `n<=3`.  A standalone manuscript must make that dependency explicit.

## Strongest remaining rejection

> This is an elegant infinite counterexample family, but it supplies only the
> negative side of the dimension/sample boundary; without a low-side upper
> theorem or a sharper characterization, the ML consequence is too narrow
> for ICLR.

This objection survives the kernel.  The family changes the answer to the
governing diagonal question and isolates a two-mode mechanism, but it does
not locate `d_c(n)`, give an algorithm, or characterize all masses.

## Paper-floor reverse audit

1. The inherited equality for `n=1,2,3` plus strict failure for every
   `n>=4` is a genuine sharp diagonal transition.
2. It changes the interpretation of equal-weight selection: one-dimensional
   behavior is not diagonally stable, and two covariance modes suffice to
   break it uniformly.
3. The native ML consequence is an unavoidable excess-risk penalty for a
   finite-population mean ERM trained on `n` optimally selected examples in
   dimension `n`.
4. A strong paper likely still needs a low-side `d_c(n)` upper theorem or an
   equally structural boundary result.
5. Estimated standalone ICLR acceptance probability: `20%` (subjective,
   not a mathematical output); with a matching low-side theorem, materially
   higher.
6. Strongest reject sentence is the one displayed above.
7. Recommendation: authorize a bounded Idea/Program investment audit focused
   on whether one additional source-backed bridge can supply the low side;
   do not authorize a paper yet.
