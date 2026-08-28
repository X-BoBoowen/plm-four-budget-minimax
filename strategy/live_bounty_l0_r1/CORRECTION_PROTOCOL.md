# LIVE-BOUNTY-L0-R1 correction protocol

## Frozen identity

- Phase: `LIVE-BOUNTY-L0-R1 — PRODUCT-THRESHOLD PRIVACY CORRECTION AND TERMINAL RECLASSIFICATION`.
- Freeze time: `2026-08-12T16:41:39.7609964+08:00`.
- Authority: the PI accepts the SYMCURR closure, LB1 status, and LB2 status,
  but withholds acceptance of the product-threshold `EXACT PROOF` label and of
  every L0 terminal justification that treats that lemma as a decisive knockout.
- This is a capped correction. It is not a new LB2 search, target family intake,
  proof program, Idea, Program, experiment, or paper phase.

## Input integrity at freeze

| Input | Expected / observed SHA-256 | Status |
|---|---|---|
| `theory/live_bounty_l0/PRIMARY_PROOF.md` | `A06A2BA39FAB9D64034D98539251CEF21DDF58747C49F8D93728F0C0CBD40697` | match |
| `theory/live_bounty_l0/PROOF_AUDIT.md` | `CF570EE55989951A632BA3E95191847CA3A414A2F2BD42A6FDCABEAE4370A124` | match |
| `theory/live_bounty_l0/DEFINITIONS.md` | `0054A90FAB4890900E38C4267CFD83C2C6F725EA82AE624EC5AEF5EE377738F5` | recorded input |
| `literature/live_bounty_l0/LB2_STATUS.md` | `A46C34FF987BC048AA13A14405D86486D2CFE0F5908971B98CD570FA47888F3C` | match |
| `strategy/live_bounty_l0/FINAL_DECISION.md` | `673701B7495EAC5702154DA8D12619701C85540A1CB4902CC37F815ABC17D906` | match |
| `review/LIVE_BOUNTY_L0_RED_TEAM.md` | `D8A71315171355924B4FCA05D3E003ED14E300DF161D3FA1AEF71D921491450A` | match |
| incoming `DECISION_LOG.md` | `E1D054DBFBB11A5CE142B6AD9562A45BA07C36A00295F97801BF4F9FCFCDA0CF` | recorded input |
| incoming `PROJECT_STATE.md` | `22A5963D106B432ED71DA72BFD40BD254A8B45FB9C71B93C6A3CC654940AB1FD` | recorded input |

The listed original L0 files are immutable historical inputs. R1 may supersede
their claims only through new R1 files and final state records; it may not edit
them.

## Observation state at freeze

Observed before freeze:

1. the PI-specified logical concern: the original mechanism changes from a
   fixed output below `m_0` to a randomized learner at and above `m_0`;
2. the identities and hashes of the historical L0 inputs;
3. the source titles already recorded by L0.

Not observed before freeze:

- a formal branch-boundary counterexample;
- any newly inspected base-learner theorem, proof, algorithm, or adjacency
  definition;
- any R1 repair construction, privacy calculation, asymptotic substitution, or
  terminal result.

## Required first result

Before attempting a repair, prove or refute the original implication using an
explicit add/remove neighboring pair of sizes `m_0-1` and `m_0`, a data-
independent `0`-DP randomized base mechanism, and an output event with exact
probabilities. The result must distinguish failure of the generic implication
from failure of any particular threshold learner.

## Unique repair route

The only admissible repair is:

> For every block and every block sample size, invoke one and the same audited
> add/remove-DP threshold-learning mechanism. Sample size may enter the accuracy
> proof but may not select between mechanisms or output laws.

The audited algorithm may take the actual sample as input and may use fixed
public target parameters. It may not branch on `|S_j|` to choose a different
mechanism. For small samples it must still execute the same randomized map; no
accuracy guarantee is required there.

## Pre-authorized adjacency treatment

1. If the primary theorem already proves add/remove adjacency for the same
   algorithm on all finite input lengths, use it with the exact stated constants.
2. If the paper states only substitution adjacency, R1 may not cite a generic
   “standard conversion.” It may succeed only by one of the following two
   analyses of that same algorithm:
   - prove directly from the algorithm and its primitive mechanisms that its
     output laws satisfy the add/remove inequality for every neighboring pair,
     including neighboring lengths; or
   - use fixed-cap public-dummy padding with one fixed-length substitution-DP
     invocation, but only after proving both that one add/remove change becomes
     one substitution and that the cited accuracy proof remains valid for the
     padded, generally non-i.i.d. input. Failure of either obligation kills this
     conversion. Padding is not presumed valid.
3. Once add/remove privacy is established with parameters
   `(epsilon_0,delta_0)`, one substitution is analyzed as delete then insert:

   `epsilon_sub = 2 epsilon_0`,

   `delta_sub = (1+exp(epsilon_0)) delta_0`.

   This direction is the only group-privacy conversion allowed.

No pure-DP replacement, public block counts, fixed per-block sample sizes,
private count branch, second base learner, or post-result repair switch is
admissible.

## Base-learner audit gates

The exact primary full text must identify theorem/lemma number, adjacency,
mechanism definition for all lengths (including zero), accuracy quantifier over
all `m>=m_0`, properness, and complete `N,alpha,beta,epsilon,delta` dependence.
An abstract, snippet, secondary survey, or inferred convention is insufficient.
If the algorithm is undefined at any random block size or only guarantees one
fixed sample size without a valid monotonic extension, repair fails.

## Accuracy and asymptotic gates

The light/heavy decomposition, binomial conditioning, Chernoff constants, and
both union bounds must be rederived. A finite theorem may survive only with its
actual quantifiers.

The asymptotic knockout additionally requires, without circularity,

`N_k=2^(2^k)`, `alpha=beta=1/10`, `epsilon=1`, `delta_k=2^(-k^2)`,

and an explicit `n_k` satisfying

`n_k=o(log |C_{k,N_k}|)` and `delta_k=o(1/n_k)`.

If this cannot be proved from the audited theorem, every “far below
`log|C|`” claim is withdrawn even if a finite upper bound remains.

## Evidence and testing

- Privacy: exact inequalities only; tests cannot certify DP.
- Combinatorics: exact proof controls; exhaustive integer enumeration may be a
  `CERTIFIED FINITE` sanity check.
- Numerical/asymptotic substitution: may check arithmetic but cannot replace a
  quantified proof.
- Search non-hit, failed endpoint, timeout, and solver failure have zero evidence.

The four original L0 tests must be rerun and labeled cardinality/VC-only.

## Terminal rules

Exactly one controlling terminal is legal:

- A: `LIVE-BOUNTY-L0-R1 REPAIR CERTIFIED — PRODUCT-THRESHOLD KNOCKOUT RESTORED; L0 CLOSED AT ZERO TARGET`, only if branch flaw, always-run privacy,
  base-theorem quantifiers, finite accuracy, and the required asymptotic knockout
  all pass.
- B: `LIVE-BOUNTY-L0-R1 REPAIR FAILED — PRODUCT-THRESHOLD KNOCKOUT WITHDRAWN; L0 CLOSED AS INCONCLUSIVE AND LB2 REMAINS UNEXHAUSTED`, if any required
  obligation fails.
- C: `AUTHORITY OR INPUT INTEGRITY BLOCKER`, only for a genuine authority/hash
  failure.

A and B both retain 12%, zero active Idea/Program/paper, no LB2 successor, and
no claim that LB2 is solved or exhausted.

## Amendment rule

This protocol is frozen before theorem lookup, counterexample construction, and
repair work. Any correction must be appended with time, reason, exact clause,
observation state, and proof that it does not broaden the unique route or relax
a terminal gate. Result-aware amendments are void.
