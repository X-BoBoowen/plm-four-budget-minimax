# Frozen DIMTRANS-INVEST-A1 package definitions

**Freeze time:** `2026-08-13T15:18:59.8689735+08:00`

The four packages below are mutually exclusive allocation decisions.  Their
statements are candidates for audit, not established results.

## P0 — Standalone diagonal transition

Candidate package:

\[
 F(n,n)={2n\over2n-1}\ (n=1,2,3),\qquad
 F(n,n)>{2n\over2n-1}\ (n\ge4).
\]

Already proved/accepted: the exact small cells and explicit strict infinite
lower family.  The audit must decide whether the two-mode mechanism, explicit
finite populations and threshold at four constitute a complete ICLR story
without claiming a global value or an algorithm.  Fatal issues include a
direct collision, unnatural diagonal, construction-only depth, or ML impact
below the paper floor.

## P1 — Exact critical dimension

Candidate package:

\[
 d_c(n)=\max\{d:F(d,n)=2n/(2n-1)\}=3\qquad(n\ge4).
\]

Required low side: `F(3,n)=2n/(2n-1)`.  Required high side:
`F(4,n)>2n/(2n-1)`.  P1 is investable only if both sides plausibly follow
from one central structural bridge.  If the low-side universal selector and
high-side parametric lower family remain independent, P1 fails by definition.
Probe A is a falsifier of the low-side statement; Probe B tests bridge unity.

## P2 — Proportional dimension transition

Candidate package: a natural observable boundary in `rho=d/n` separating a
one-dimensional-constant regime from a strictly worse two-mode regime, with
matching or near-matching sides.  A lower region alone is not a package.
Investability requires one quantity, explicit quantifiers, a finite set of
regimes and one bridge controlling both sides.  Infinite residue-class cell
switching or a second low-side breakthrough is fatal.

## P3 — Sharp diagonal value/gap

Candidate package: a global exact `F(n,n)`, a matching upper bound for the
current family, or a sharp worst-case asymptotic expansion.  The exact
pointwise categorical value at the selected mass is not a global upper bound.
If completion requires control of all mass vectors and all PSD support Grams
through a new global theory, P3 is classified as multiple-breakthrough/high
risk rather than inferred from K0.

## Common package card fields

The tournament must record for every package:

1. exact candidate theorem;
2. ICLR relevance;
3. surprise;
4. closest primary theorem;
5. current proof assets;
6. missing lemmas;
7. central-breakthrough count;
8. failure fallback;
9. conditional complete-ICLR probability;
10. compute dependence;
11. strongest Reviewer-2 rejection;
12. expected value versus null.

Probabilities are decision aids, not theorem evidence, and may not be
arithmetically averaged into the terminal.
