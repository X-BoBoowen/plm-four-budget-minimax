# Proof Audit

## Dependency chain

1. Strict interior makes `m>0` and supplies treatment-channel slack.
2. The three-point channel has exact mean `z gamma`, exact variance `v_-`,
   strict probabilities, and the authoritative envelope.
3. The Bernoulli response channel yields a legal PLM with strict atoms and
   exact class membership under one public finite M1 pair.
4. Finite-class Massart bounds separately put `G_mu` below budget `s` and
   `G_pi` below budget `t` using `w=s wedge t`.
5. The chosen `Delta` creates one common sign-averaged six-atom reference.
6. G1 and an independent raw-mass G2 calculation give the same kernels,
   bounded by `w^2/9` and `w^2/256`.
7. Walsh orthogonality and exact pair counting produce the finite-mixture
   chi-square identity.
8. The frozen exponent gives cross-label TV below `1/4`, so expected-L1
   testing yields the nonparametric `w^2` lower.
9. K6's already-certified native `q` lower closes only the complementary
   small branches.

Every arrow above is discharged in a named analytic certificate.  Program
tests are secondary consistency checks.

## Quantifier audit

- `rho` is fixed before the tuple-dependent constant is chosen.
- The claim is uniform over every `n>=1` and all four budgets.
- For each parameter point the adversary may select a legal public finite
  pair; that pair is identical under all hypotheses used by its prior.
- The learner knows the pair and is otherwise arbitrary and Borel.
- Approximation errors are zero, so `a,b` are genuinely unrestricted.
- The two stochastic radii are verified separately, rather than inferred
  from `w` by nomenclature.
- Coordinate/sign priors vary nuisance truths only within the public pair.
- Label priors have different targets but the same observation space and one
  common reference.
- Branch lower bounds concern the same minimax number and are never summed.

## Constant audit

The nonparametric coefficient is

`m/[8192(v_-+m^2/16)]`.

The small-branch coefficient is `c_q,rho/4`, with the K6 constant
`c_q,rho=3 min{B0/16,B0/(16sqrt(v_-))}/8`.  Their minimum is strictly positive
for each fixed strict-interior tuple.  The proof does not claim a universal
constant over all such tuples.

## Reviewer-2 technical objection

The most dangerous correctness objection is that publishing the exponentially
large Walsh dictionaries lets an unrestricted learner identify the nuisance
coordinate and defeats the label mixture.  This is answered at the correct
level: the prior averages over that same public dictionary, and the exact
mixture-TV inequality upper-bounds the testing advantage of every measurable
rule, including full enumeration.  Computational hardness is neither assumed
nor needed.

No fatal mathematical gate remains.  Attribution and paper-level significance
are separate questions and cannot invalidate or inflate this scoped result.
