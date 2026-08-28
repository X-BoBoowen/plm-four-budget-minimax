# JDP-ADV-LB-K0 Transcript-Contraction Attempt

Status: `NOT EXECUTED AFTER CERTIFIED FALSIFIER — STOPPING RULE APPLIED`

## 1. Preregistered route

The only allowed positive route was:

`neighbor chains -> future-action contraction -> sign recovery error
 -> delta accounting -> weighted sign regret`.

## 2. Why work stopped

`PHASE_PRIVATE_FALSIFIER.md` proves a legal future-only JDP upper
`o(d^(3/4)sqrt(T/epsilon))` on the exact family along an allowed sequence.
Therefore the proposed contraction conclusion itself is false. Continuing to
seek a proof would violate the frozen falsifier-first stopping rule.

In particular, no chain inequality can validly imply the preregistered
weighted sign-error deficit uniformly over this family. The private experts
learner supplies the explicit counter-witness algorithm. This locates a false
conclusion, not a missing technical trick.

## 3. Claims not made

- No neighbor-chain theorem was disproved outside the exact family.
- No lower bound for pure DP was audited.
- No statement is made about adaptive contexts or other parameter codes.
- No estimation lower theorem, bandit embedding, LP, or numerical search was
  attempted after the exact falsifier.
- No search non-hit is used as evidence.

Disposition: `POSITIVE ROUTE TERMINATED BEFORE DERIVATION`.

