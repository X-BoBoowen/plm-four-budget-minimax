# Corrected product-threshold theorem attempt

Status: `WITHDRAWN / REPAIR FAILED`.

There is no certified corrected theorem in LIVE-BOUNTY-L0-R1.

## The statement that would have been needed

Let \(B_{N,\eta,\gamma,\varepsilon_0,\delta_0}\) be **one randomized map on
the disjoint union of all finite labeled samples**.  The required premise was:

1. \(B\) is \((\varepsilon_0,\delta_0)\)-DP for every add/remove pair,
   including pairs of different lengths;
2. the very same \(B\) is defined at lengths \(0,1,2,\ldots\);
3. for every \(m\ge m_0\), its output on \(m\) i.i.d. realizable threshold
   examples has error at most \(\eta\) with probability at least
   \(1-\gamma\).

Under that premise, applying \(B\) to every block without a count branch would
give the finite product theorem with

\[
n\ge \frac{2k}{\alpha}
 \max\left\{2m_0,8\log\frac{2k}{\beta}\right\},
\quad
\varepsilon_0=\varepsilon/2,
\quad
\delta_0=\frac{\delta}{1+e^{\varepsilon/2}}.
\]

This is a conditional schema, not a theorem proved in R1.

## Withdrawal reason

Yan's Theorem 11/Algorithm 2 does not certify premise 1 or 2 and does not
certify premise 3 for one all-length mechanism.  Cohen et al.'s add/remove
private internal primitive does not transfer these properties to Yan's outer
learner, and the fixed-cap padding route lacks an i.i.d.-accuracy theorem.

Therefore the product-threshold `EXACT PROOF` label and every asymptotic
knockout derived from it are withdrawn.  The exact cardinality and VC-dimension
facts remain valid historical combinatorics, but are not a private-learning
upper bound.

