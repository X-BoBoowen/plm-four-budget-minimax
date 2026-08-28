# ALS-CORE-K0 phase-transition target freeze

**Freeze time:** `2026-08-10T18:40:56.3966242+08:00`  
**Status:** `FROZEN AFTER PROTOCOL / MODEL / ALGORITHM AND BEFORE DERIVATION / SIMULATION`  
**Truth status:** `HYPOTHESIS — UNPROVED — NOT NOVELTY-AUDITED`.

## 1. Positive target

### Candidate theorem P (`UNPROVED`)

There exist universal constants `C0,C1>0` and an integer `q>=0` such that, for every sufficiently large `r`, every `n>=r^3`, every

```text
delta in [r^-3,1/4],   epsilon in (0,1/10),
```

and every integer width in the explicitly subquadratic window

```text
ceil(C0 r log(r/delta)) <= k <= min(n-1, floor(r^2/log r)),
```

the frozen TensorLy-0.9 sequential ALS map, initialized by its frozen independent `Uniform[0,1)` factors, has no singular update and reaches

```text
||T - [[X^t,Y^t,Z^t]]||_F <= epsilon ||T||_F
```

within

```text
t <= T_pos := ceil(C1 r^q log(1/epsilon) log(r/delta))
```

complete sweeps with probability at least `1-delta`, jointly over the frozen normalized-Gaussian tensor and initialization. Its finite-precision implementation has arithmetic runtime polynomial in `n,k,r,log(1/epsilon),log(1/delta)`.

The upper endpoint makes the subquadratic claim nonvacuous. If no universal `C0,C1,q` can be supported, the target fails. It is not permitted to replace `r log(r/delta)` by an arbitrary `o(r^2)` expression after observing evidence.

## 2. Complementary negative target

### Candidate theorem N (`UNPROVED`)

There exist universal constants `c0,pi0,eta0>0`, an integer `p0>=1`, and `c0<C0` such that for all sufficiently large `r`, `n>=r^3`, and at the same-algorithm width

```text
r <= k <= floor(c0 r log r),
```

with probability at least `pi0` over the same tensor and frozen initialization, at least one of the following certified outcomes holds:

1. every complete iterate through `t<=r^p0` has relative loss at least `eta0`; or
2. the iterates converge to a stable fixed point/cycle whose relative loss is at least `eta0` and whose basin has probability at least `pi0`; or
3. a singular update occurs on an event of probability at least `pi0`, and that event is stable to the frozen random-factor perturbation.

An initial missing maximum-correlation component, a failed numerical solve, or a finite-run non-hit is not sufficient. The certificate must include the event/attractor, objective gap, stability/basin, probability, and time/asymptotic statement.

## 3. Matching-transition bar

`CERTIFIED r log r PHASE TRANSITION` requires P and N for the identical model, initialization, update rule, singular semantics, and objective, with only universal constant or predeclared logarithmic differences. A proxy coupon transition does not qualify.

## 4. Required core mechanism

The only admissible positive mechanism is:

```text
exact update -> true-factor coordinates -> multiround diagonal/coverage amplification
-> basin entry -> contraction.
```

It must avoid assuming that one iterate spans the entire `r^2` pair-feature space. Conversely, proving that the required diagonal projection cannot amplify when `k=Theta(r log r)` may support N only after a stable same-model probability certificate.

## 5. Order parameters frozen for audit

At every complete sweep the validator may record:

1. relative Frobenius objective;
2. true-component coverage: for each `j`, the largest normalized triple overlap across algorithmic columns, summarized by the minimum and covered fraction;
3. duplicate occupancy under a deterministic argmax/tie rule;
4. diagonal overlap mass versus off-diagonal pair-feature energy;
5. smallest singular value and condition number of each Khatri--Rao Gram;
6. factor/column norm extrema.

These are diagnostics, not circular definitions of success.

## 6. Knockout interpretations

- A certified violation of P at its claimed asymptotic scaling closes the `r log r` hypothesis; it does not prove a quadratic lower bound.
- A clear preregistered robust finite-scale refutation can trigger `HYPOTHESIS FALSIFIED — CLOSE WITHOUT CREDIT`, but only if the failure is not solver/finite-precision artefact and the frozen fatal-gate standard is met.
- Favorable experiments cannot certify P.
- Failure to prove P or N yields `KERNEL INCONCLUSIVE — PARK WITHOUT CREDIT` unless a valid structural theorem crosses the separate signal bar.

## 7. Boundary cases required in proof audit

`r=1,2`; `k<r`; `k=r`; `k>=r^2`; exact diagonal orthogonal factors; small Gram perturbation; unequal weights as an out-of-model stress test; singular initialization; column rescaling; and permutation symmetry.

## 8. Amendment rule

Immutable. Any correction is append-only, time-stamped, states whether derivation/simulation had been observed, and may not move the width target to preserve a positive narrative.
