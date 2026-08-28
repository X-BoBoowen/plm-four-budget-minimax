# Spike-Class Falsifier and Repair Certificate

## Original implication under attack

The invalid implication is:

> approximation budgets plus positive-radius localized Rademacher control force a fixed pointwise candidate envelope.

## Spike construction

Fix `r>0` and choose `L>r`. Let `E` be an event with probability

\[
p=(r/L)^2,
\]

and take the two-function public class

\[
\mathcal G_L=\{0,L\mathbf 1_E\}.
\]

The nonzero difference has `L2` norm exactly `r`. For every local radius containing it,

\[
\mathbb E\left|\frac1n\sum_{i=1}^n
\epsilon_i L\mathbf 1_E(X_i)\right|
\le L\sqrt{p/n}=r/\sqrt n.
\]

Thus normalized localized complexity can remain of order `n^{-1/2}` while the pointwise envelope `L` is arbitrarily large. Approximation to a bounded truth also does not rule out the unused spike candidate.

## Candidate-C2 result

For any fixed old tuple `(B0,v_-,v_+,c_rad)`, choose `L` arbitrarily large while keeping the same `r`. The old displayed field can admit the pair while the asserted `8B0` joint envelope fails. Therefore the old uniform-envelope step is not proved.

## E2 result

Under E2, a public pair is admissible only if every candidate is bounded by the fixed `B_G`.

- If `L>B_G`, `G_L` is inadmissible and cannot enter the outer supremum.
- If `L<=B_G`, its difference class has envelope at most `2B_G`; all process constants depend only on fixed `rho`.

The spike no longer produces an unbounded pair-dependent range term.

## Why this is not theorem circularity

The E2 condition is stated on observable public functions before the law and data. It is not defined by the final risk, by whether the proof succeeds, or by an unknown truth. Membership can be checked from the supplied representation/evaluation interface as a declared model condition.

## Mutation expectation

Deleting the fixed `B_G` field must make the uniform-proof validator fail. Reintroducing an `L>B_G` spike must either fail public-pair admissibility or explicitly open the uniform-envelope proof obligation. A search non-hit is not used.
