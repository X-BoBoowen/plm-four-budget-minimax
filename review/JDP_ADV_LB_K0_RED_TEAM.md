> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# JDP-ADV-LB-K0 Adversarial Red Team

Status: `THREE-LENS REVIEW COMPLETE`

## Reviewer 1 — Privacy and causal-interface audit

### Major attack 1: the expert loss depends on the selected bandit action

This would invalidate a static one-record reduction. The final learner avoids
it: only exploration rewards enter PSD, and exploration uses an independent
sign `S_t`, not PSD's expert. Hence `L_t` is a function of the raw record and
independent coins only. Exploitation rewards are discarded.

Verdict: resolved.

### Major attack 2: future records cascade after one private change

They do not. Every future PSD input is either zero or determined by its own
record and independent exploration sign. It never depends on a prior private
expert. The input streams are literal one-vector neighbors.

Verdict: resolved.

### Major attack 3: two blocks silently spend twice the budget

For a replacement in one block, the other block's entire law is identical,
and block two uses a fresh independent seed. Multiplication by an identical
law preserves the original DP inequality. This is genuine parallel
composition, not sequential composition.

Verdict: resolved.

### Residual objection: pure DP

The certificate uses allowed positive `delta`. It does not settle pure DP.
That limitation is fatal only to an overbroad interpretation, not to the
refutation of a theorem quantified over every allowed `delta`.

Reviewer 1 recommendation: accept Terminal A with the pure-DP boundary stated.

## Reviewer 2 — Lower-bound and asymptotic audit

### Major attack 1: the nonprivate scale might already match the target

False on the decisive sequence. The exact one-reward full-information
reduction plus Hedge gives `O(sqrt(dT))`, while the target is
`d^(3/4)sqrt(T)`; their ratio is `O(d^(-1/4))`.

Verdict: resolved.

### Major attack 2: exponential `T` is an artifact of changing the family

No. Exact balance of all `2^b` rows already forces exponential-compatible
divisibility. `T=2^d` is a legal subregime of the frozen family, not a new
code. A universally quantified lower must hold there.

Verdict: resolved.

### Major attack 3: unknown big-O constants cannot contradict fixed `c_0`

Every normalized upper term converges to zero. Therefore for any finite
universal theorem constant it eventually falls below `c_0`. No numerical
constant estimate is needed.

Verdict: resolved.

### Strongest surviving objection

The private upper is exponential-time in `b`. That cannot save the candidate,
which explicitly ranges over computationally unbounded learners.

Reviewer 2 recommendation: kill the exact family; do not generalize.

## Reviewer 3 — Literature, collision, and ICLR-bar audit

### Major attack 1: the private upper is merely asserted

Asi et al. (COLT 2023) Algorithm 1, Theorem 2 and Corollary 3 supply the exact
private-OPE privacy and utility interface. The new work is only the explicit
sparse-exploration contextual-bandit reduction and its causal audit.

Verdict: resolved at kernel level.

### Major attack 2: this is a publishable positive theorem

No. It is a family-specific closure produced by an existing private-OPE
algorithm plus an elementary reduction. It earns zero novelty, Idea, Program,
proof, or paper credit and is below a standalone ICLR bar.

Verdict: the correct action is closure, not promotion.

### Major attack 3: newer lazy-OPE work could be hidden collision

The 2024 L2P theorem is openly recorded as a stronger adjacent upper. It
corroborates rather than creates novelty. The 2023 theorem already suffices.

Reviewer 3 recommendation: Terminal A; stop literature/proof investment.

## Cross-review synthesis

All three reviews agree on the decisive point: a data-independent exploration
wrapper turns the two-action stochastic feedback into sparse bounded expert
losses without action-dependent privacy feedback. Published approximate-private
OPE then yields a uniform same-family upper below the frozen target on an
infinite legal sequence. The lower statement is false, not merely unproved.

The terminal must remain narrow. It does not close pure DP, other hard
families, adaptive contexts, general adversarial-context JDP, or the larger
Azize--Basu question.

