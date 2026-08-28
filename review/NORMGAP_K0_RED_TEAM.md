> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# NORMGAP-K0 Reviewer-2 report

## Recommendation

Reject any positive allocation.  The kernel accurately diagnoses why the
published PARTITION reduction leaves a norm caveat, but does not close that
caveat in either direction.

## Reject-level objections

1. The strongest fully general new proof is a scalar subset-sum Gibbs DP.  It
   is useful for falsification but not an ICLR-level result.
2. G1 exploits weak NP-hardness; no strong-NP source survives the one-scalar,
   bounded-norm requirement.
3. C1's copy variables are not copies under a product base.  Enforcing their
   equality would require constraints not supplied by rank one.
4. C2 is a public polynomial mixture and is sampled componentwise.  An
   exponential mixture would simply hide the cost in the score oracle.
5. C3's easy generator does not give an easy noised posterior mean.  This is
   the central invalid-reduction risk.
6. The G3 argument kills the frozen rare-component mechanism but is not a
   universal exact-score query theorem.  It cannot be promoted to H2 success.
7. The exact-real source oracle is more powerful than a Turing oracle.  A
   complete bit-complexity lower bound still needs a tolerance/robustness
   specification.
8. Koehler et al. already contain the large-negative-spike PARTITION ancestor;
   the source mechanism itself is not new.
9. Mikulincer--Sohn give fast mixing in a substantial structured negative-
   outlier Ising regime.  This is consistent with, and makes less surprising,
   the failure of bounded cube families.
10. Xun--Price prove score-query lower bounds only with approximate score
    estimates.  Importing that theorem would violate the frozen exact-score
    setting.
11. No target family simultaneously passes norm, oracle, scalar-constraint,
    mass-gap, and decoding gates.
12. The null conclusion must not be inflated into a universal algorithm or a
    proof that bounded-norm hardness is false.

## Strongest defensible message

The exact source mechanism needs large numeric coefficients, and its natural
bounded-coefficient product/mixture repairs collapse to projection-state DP;
the obvious structured and rare-component escapes fail their oracle gates.
This is a disciplined reason to park the line, not a positive theorem signal.

## Terminal advice

Use Terminal D.  Terminals A and B lack the required arbitrary-base theorem;
Terminal C would overstate family failures as falsity or collision; Terminal E
would overstate an access-model caveat that can be cleanly separated from the
main norm obstruction.

