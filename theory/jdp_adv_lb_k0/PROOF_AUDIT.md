# JDP-ADV-LB-K0 Proof Audit

Status: `ADVERSARIAL AUDIT COMPLETE`

## 1. Model/family checks

| Check | Result | Evidence |
|---|---|---|
| finite family | pass | explicit finite permutation count |
| nonempty regime | pass | `d=4k,T=2^d,k>=2` |
| action norm | pass | each Rademacher row has norm one |
| parameter norm | pass | `gamma<=1/8` |
| reward probability | pass | margin `<1/2` |
| fixed-before-interaction contexts | pass | all permutations chosen before coins |
| total-regret cap branch | pass | frozen regime selects the second branch |
| harmless ties | pass | zero margin gives zero pseudo-regret |

No Terminal-D defect was found.

## 2. Nonprivate baseline checks

The sign-corrected reward `Z=sigma Y` has conditional mean `mu` for every
chosen sign. Hence one observed reward yields the whole finite expert loss
vector. Hedge's regret is pathwise, and comparison to the true expert is valid
because the hindsight best has no larger realized loss. This gives the stated
`O(sqrt(dT))` expected pseudo-regret without a covariance or order assumption.

The baseline is strictly little-o of the target on the same exact family and
same parameter sequence.

## 3. Falsifier privacy attacks

### Current action leakage

Allowed: the changed record's current action is outside the future-only
output. The record is consumed only after that action.

### Context-dependent loss vector

Allowed: on exploration, a replacement may change all `N` loss coordinates,
but it changes only one vector in `[0,1]^N`, exactly PSD adjacency. On
exploitation the record is ignored.

### Current private expert dependence

Eliminated: exploration uses an independent sign. Therefore the record-to-loss
map does not depend on the current private expert.

### Cascading future records

Eliminated: future sparse losses depend only on their own raw record and
independent exploration coins, never on a previous/current expert. The DP
input streams are genuine one-vector neighbors.

### Shared randomness

PSD's shared randomness is inside its published full-output DP theorem.
Exploration coins are independent and may be conditioned on before averaging.
Block seeds are independent.

### Parallel composition

For a one-record replacement, exactly one half's PSD input changes. The other
half's output law is identical; multiplying it into the DP inequality leaves
`(epsilon,delta)`, not `(2epsilon,2delta)`.

### Delta

The contradiction uses the allowed positive value
`delta=epsilon/(100T)`. It does not purport to refute a separately quantified
pure-DP theorem. It does refute the frozen universal-in-`delta` statement.

## 4. Falsifier utility attacks

### Obliviousness

The row order is fixed, and latent rewards and exploration coins can be drawn
before PSD's independent randomness. Conditional on them, sparse losses are
oblivious. The theorem is uniform over their values.

### Sampling bias

`E_t` is independent of the current expert and latent reward, so the expected
sparse excess is exactly `rho` times full excess. No representativeness of a
prefix is invoked.

### Exploration cost

It is not bounded by `rho T` alone. The exact cube calculation gives the
sharper `rho T gamma/sqrt(m)=O(rho X)`.

### Exponential expert count

Only `ln N=b ln2` enters regret. Runtime is exponential, but the lower claim
quantifies over computationally unbounded learners.

### Unknown constants

Every normalized upper term tends to zero. Hence any fixed published
big-O constant is eventually smaller than the fixed `c_0` threshold.

## 5. Exact versus heuristic

- Family algebra, Gram identity, margin mass, privacy reduction, regret
  reduction, and little-o limits: `EXACT SYMBOLIC`.
- PSD privacy/utility: `PUBLISHED-EXACT` at its theorem interface.
- Small cube enumerations in `TEST_LEDGER.md`: exact integer sanity checks,
  not proof substitutes.
- LP/solver/floating-point search: not run.

## 6. Mandatory boundary matrix

| Boundary | Audit verdict |
|---|---|
| `T=1` | future privacy is vacuous; outside the frozen divisible/high-`T` regime and cannot support the candidate scale |
| `d=4` | `b=1`; the two oriented rows induce one unordered action set per block, so this is a repeated two-arm warning case, not the asymptotic contradiction sequence |
| one effective row per block | phase reset is especially powerful; no claim of hardness is inferred from orientation multiplicity |
| repeated rows | handled uniformly by PSD; repeated records do not add privacy budget because adjacency is event-level and PSD protects the full output |
| arbitrary permutations | PSD utility is conditioned on an arbitrary oblivious sparse loss sequence; no random-order assumption is used |
| `epsilon -> 0` | not tested by the decisive sequence; the family lemma is killed at the allowed value `epsilon=1` |
| `epsilon=1` | exact value used by the contradiction |
| `delta=0` | not falsified separately; Corollary 3 uses positive `delta` |
| maximum `delta` | exact contradiction uses `delta=epsilon/(100T)` |
| `gamma -> 0` | occurs exponentially fast on `T=2^d`; all reward probabilities remain valid and the regret comparison retains its exact normalization |
| zero-information parameter pairs | the full cube spans each active block, but zero-margin rows are harmless; inactive coordinates are fixed at zero, not hidden parameters |
| current-context use | current `A_t` freely determines `a_t`; only a record's future suffix is protected |
| shared randomness | PSD shared coins are inside its theorem; exploration and block seeds are independent and audited separately |
| same-family nonprivate performance | `O(sqrt(dT))`, strictly below the target on the same sequence |
| nonprivate-dominated regime | not used; the chosen sequence has target/nonprivate ratio `Theta(d^(1/4)) -> infinity` |

## 7. Where the lower lemma fails

The most likely false step is precisely the proposed conversion from future
privacy to a cumulative sign-error deficit. Sparse data-independent
exploration converts the stochastic two-action feedback into bounded
full-information expert losses, and approximate-private low-switching OPE
learns those losses at a rate below the claimed deficit. Block reset removes
cross-half influence. Thus the family does not force the contraction deficit;
the failure is not in the final sign-error-to-regret identity.

## 8. Terminal audit

Terminal A is triggered by a legal same-family private learner. Terminal B is
impossible because the candidate conclusion is false. Terminal C is too weak
because the evidence is decisive. Terminal D is false because the normalized
family is internally consistent.
