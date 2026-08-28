# Frozen Route S1 — sampling consequence audit

## Selected authoritative sampler theorem

The frozen S1 instance is Chen, Chewi, Li, Li, Salim, and Zhang (ICLR 2023),
Theorem 2 plus its bounded-support projected `W_2` corollary (Corollary 5).
This is the theorem lineage used by Moitra--Risteski--Rohatgi Theorem 2.4.

For the Ornstein--Uhlenbeck forward process, at reverse-grid times `kh`, the
theorem assumes

`E_{Q_{kh}}||s_hat_{kh}-grad log Q_{kh}||^2 <= epsilon_score^2`.

Under Lipschitz target scores its TV bound has the explicit score term
`epsilon_score sqrt(T)` in addition to forward convergence and discretization
terms.  For a target supported in a radius-`R` ball, the early-stopped,
projected corollary gives a polynomial-step `W_2` guarantee without requiring
the clean law to have a density; its displayed sufficient score accuracy is
`epsilon_score <= tilde O(epsilon)`.  More precisely, its displayed projected
sampler uses

`N=tilde Theta(d^3 R^8 (R max sqrt(d))^4/epsilon^12)`

grid steps and returns `W_2<=epsilon`.  For the present target one may take
`R=C` because the clean linear tilt has the same support as `p`.  The score
error is measured under each *target* forward marginal, not under the base
marginal.

The noising conventions match after setting `t_sigma=e^{-u}` and
`sigma=sqrt(1-e^{-2u})` at forward time `u`.  Initialization is the standard
Gaussian approximation at large forward time; the algorithm uses an OU/DDPM
reverse discretization and projects to the target support ball for the `W_2`
claim.

## Exact failure point for the frozen route (`EXACT PROOF`)

The frozen oracle supplied to S1 is

`hat s_frozen=t v+hat s_sigma^p(x+a v)`.

The theorem's premise requires approximation to

`s_sigma^{q_v}=v/t+s_sigma^p(x+a v)`.

Their difference is `e_sigma(x+a v)-a v`.  Even when the base score is exact,
the target-marginal mean-squared error is `a^2||v||^2`.  Thus the requested
Algorithm-1 transform is not Algorithm 1 and cannot be inserted into the
selected theorem as an exact oracle or as an error preserving oracle.  The S1
route fails before any time integration, dimension dependence, or
discretization calculation can establish the frozen claim.

This is a false-target failure, not a result that the sampler output is far
from `q_v`.

## Diagnostic substitution for the source-correct map (`CONDITIONAL`; zero credit)

This paragraph does not amend the frozen target.  It records what the standard
reduction would say if the coefficient were corrected to `v/t`.

At every grid noise `sigma_k`, suppose a base `L^{2r}` condition

`E_{p_{sigma_k}}||e_k||^{2r} <= eta_{r,k}^{2r}`

holds.  Then the target marginal error satisfies

`epsilon_{score,k}^2 <= K_{r,k} eta_{r,k}^2`,

where

`K_{r,k} <= exp(2C||v||+
 sigma_k^2||v||^2/[2(r-1)t_k^2])`.

Thus a pointwise-grid version of Chen et al.'s premise would hold with

`epsilon_score^2 = max_k K_{r,k}eta_{r,k}^2`.

The Lipschitz-score theorem would then contribute
`sqrt(T) max_k sqrt(K_{r,k}) eta_{r,k}` to TV, while the bounded-support
corollary would require this maximum to be `tilde O(epsilon)` for its projected
`W_2` conclusion.  Dimension enters through Chen et al.'s polynomial grid
complexity, not through the scalar change-of-measure factor.  Reward/noise
dependence can be exponential, and the `p=delta_0` calculation proves the
Gaussian factor in `K_r` is exact.

This is a direct Holder-plus-existing-theorem substitution.  It is not a
nonstandard sampling theorem and cannot pass the positive gate.

## Related sampler-mismatch theorem

Liang, Ju, Liang, and Shroff (ICLR 2025) analyze a generic score-mismatched
DDPM.  Their mismatch and score-estimation norms are already measured under
the target forward marginals and feed an accumulated Fisher/mismatch bias into
KL bounds.  It does not provide the frozen base-to-tilt identity, but it shows
that once target-marginal mismatch is available, propagating it to a sampler
bound is an existing theorem template rather than a new central bridge.

## Route disposition

- Robust positive theorem for the frozen transform: `NOT PROVED`; its first
  premise is false.
- Explicit sampling failure: not attempted because S2 was frozen out.
- Claim that the actual sampler fails: forbidden and not made.
- Positive sampler-level gate: failed.
