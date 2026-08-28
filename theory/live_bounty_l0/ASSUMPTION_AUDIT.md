# Assumption audit

## Native model preservation

The product-threshold probe uses finite binary classes, realizable PAC data,
central approximate DP, an unknown distribution, and improper output allowed.
It introduces no membership, equivalence, online, distribution, target, or
optimization oracle. Sample complexity is not conflated with runtime.

## Assumptions in the knockout theorem

1. **Public block identity.** `j` is part of each instance in the native domain,
   not a hidden label. This makes the direct-product construction genuinely
   decomposable.
2. **Conditional realizability.** Each block restriction is a threshold because
   the global target belongs to `C_{k,N}`.
3. **Insertion/deletion base privacy.** Used only to state clean parallel
   composition. The proof explicitly converts to the source's substitution
   privacy with two-step group privacy and constant-factor parameters.
4. **Existing threshold learner.** This is a primary-source-backed black box and
   is the reason the construction is a falsifier, not a new algorithm.
5. **Information-theoretic access to the finite class/domain.** This matches the
   source; no efficient implementation is claimed.

## Frozen-parameter check

The probe remains valid at `alpha=beta=1/16`, `epsilon=1`, and negligible
`delta<=1/(100n^2)`. Smaller `delta` only enters the existing threshold learner's
polylogarithmic terms; it does not restore `Omega(log|C|)` on the double-
exponential-domain family.

## Assumptions not made

No pure DP, proper-only lower bound, distribution dependence, public unlabeled
sample, large-margin assumption, computational restriction, or hidden concept
enumeration is used to claim hardness.

## Realism verdict

The construction is source-native but intentionally structured. Its public
decomposition is exactly why it cannot witness the desired hardness. Removing
that decomposition would define a different family and require a new central
construction bridge; it is not a routine assumption removal.

