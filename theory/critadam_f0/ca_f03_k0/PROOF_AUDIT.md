# CA-F03-K0 Proof Audit

## Audit verdict

The Gate-A certificate and C-P dynamics certificate survive the required
checks. The controlling result is family-local polynomial hitting, not a
full-class theorem.

## 1. Dimension and unit audit

K0 fixes `d=L0=L2=epsilon=1` and `Delta=kappa`; all displayed positions and
steps are dimensionless in this normalized instance. The schedule reduces
exactly to `1/[64(1+kappa)sqrt(t)]`. No hidden rescaling changes the
trajectory.

## 2. Endpoint audit

At `+/-a`, inner and outer values equal `kappa`, and gradients equal `+/-M`.
The endpoints are included in the tangent branch, but either one-sided value
gives the same first derivative. The Hessian need not exist at two null-set
points. The first step moves from `a` strictly into the inner cell.

## 3. Bias-correction audit

The recurrence uses denominators `1-0.9^t` and `1-0.999^t` at the same
oracle index as `g_t`. The direction-distribution proof uses the normalized
geometric weights, not raw EMA weights. At `t=1`, it recovers
`mhat_1=M,vhat_1=M^2`. The test suite explicitly rejects the uncorrected
mutant.

## 4. `t=1` and large-`t`

The first update is handled exactly and separately. Large time enters only
through diminishing `eta_t` and the lower bound
`eta_t>=1/[64(1+kappa)sqrt(N)]` for `t<=N`; no constant-step approximation is
made.

## 5. `kappa=10` boundary

All coarse inequalities are valid at the boundary. In particular
`M>512(1+kappa)` follows from
`M>exp(kappa)/2`, monotonicity of `exp(kappa)/(1+kappa)`, and
`exp(10)>7^5=16807` (the elementary exponential series gives `exp(2)>7`).
The base time is at least `40000`, so every bias-denominator estimate is
strict. The locator hit at `223969` is a noncertifying consistency check.

## 6. `kappa->infinity`

No exponential quantity is stored in the recurrence: `r=1/M` is used. The
analytic proof pays only `t_0=O(kappa)` for decay of the initial exponential
second moment and `O(kappa)` phase waits, followed by `O(kappa^2)` active
movement. Every bound remains uniform as `kappa` diverges.

## 7. Special positions

- `x=+a`: exact initial endpoint and inner move;
- `x=-a`: never reached before the certified hit;
- `x=+pi/4`: included in the stationarity set;
- `x=-pi/4` and `x=0`: cannot be skipped before the first hit because each
  pre-hit displacement is below `1/704`;
- outer cells: the positive outer cell is never entered because motion is
  inward, and the negative outer cell lies beyond an already-hit interval.

## 8. Sign-change timing

Before hitting, gradients and bias-corrected first moments are strictly
positive, positions decrease, and gradients are nonincreasing. A sign change
would require first crossing the closed interval `[-pi/4,pi/4]`; the step
upper bound prevents a discrete jump across it. Thus sign-change and
post-zero momentum obligations are vacuous for the hitting-time certificate,
not silently ignored.

## 9. Interval-enclosure accumulation

No interval trajectory is used in the proof, so there is no long-horizon
wrapping accumulation. The result is a finite chain of exact inequalities.
The four 100-digit trajectories remain labeled `FLOATING_LOCATOR`.

## 10. Evidence separation

- family legality, `(GG)`, first-step formula, direction lemmas, phase
  induction, and counting: `EXACT_ANALYTIC`;
- locator trajectories: `FLOATING_LOCATOR`;
- interval evidence: not needed and not claimed;
- failed dependency import and killed locator restarts: implementation
  diagnostics only.

## 11. Independent recurrence cross-check

The validation suite compares the scaled recurrence to a separately written
raw `(m,v)` recurrence for eight successive updates at `kappa=10`, including
bias correction and stabilizer. It also checks the exact first step and
endpoint branches. All checks pass. This cross-check is not a second search
representation.

## 12. Hostile reconstruction

A Reviewer can reconstruct C-P from four statements:

1. before hit, `0<q_t<1` and gradients decrease;
2. after `4000kappa` steps, `vhat<2G_0^2` with `G_0=65(1+kappa)`;
3. every factor-two gradient transition needs at most 3000 adaptation steps,
   after which `q_t>1/4`;
4. active plus adaptation steps total below `107000(1+kappa)^2`, strictly
   less than `P_0`.

No locator value is needed in this reconstruction.

## Most likely failure site

The most dangerous issue was **bias correction combined with phase-entry
indexing**: a raw bound on `v_t` does not automatically bound `vhat_t`.
The proof addresses it by placing every phase after `t_0>=40000`, where the
factor is explicitly below `1/[1-exp(-40)]`, and by preserving the normalized
invariant. Secondary risks are the monotone-likelihood-ratio direction bound
and an off-by-one at phase crossings; the final count has more than a factor-
two slack, so all ceilings and one-step transitions are absorbed.

