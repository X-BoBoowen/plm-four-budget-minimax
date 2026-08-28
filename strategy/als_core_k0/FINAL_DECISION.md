# ALS-CORE-K0 final decision

## Terminal decision

> `KERNEL INCONCLUSIVE — PARK WITHOUT CREDIT`

## Decisive evidence

1. **No direct collision:** the 2025 theorem is for parallel/Jacobi ALS at quadratic width; the standard sequential random-tensor scaling remains open in the audited sources.
2. **Exact bounded progress:** the frozen sequential update enters the true factor spans after one sweep and then obeys an exact `r x k` closed rational recurrence. In the orthogonal proxy, each block update is projection of the diagonal target onto the current pair-feature span.
3. **Quadratic mechanism isolated:** `k=r^2` can span the entire pair-feature space and makes an exact next-block fit possible; below `r^2`, multiround diagonal alignment is necessary.
4. **Positive gate not crossed:** no dependent-column alignment-amplification lemma, pathwise Gram lower bound, basin-entry theorem, local contraction result, or random-factor perturbation certificate was proved.
5. **Negative gate not crossed:** no stable positive-loss fixed point/cycle or polynomial-horizon event with nonvanishing probability was certified for the same random model at `k=Theta(r log r)`.
6. **Validation is mixed:** `k=r` often exhibits subset-like plateaus; `r log r` widths often continue slow contraction; larger width is not monotonically faster; `k=r^2` gives the expected one/two-sweep numerical sanity. None is a theorem.
7. **Structural bar not crossed:** the exact recurrence/projector identity is decision-useful but the new nonstandard theorem would have to be the missing amplification or obstruction statement. Subspace capture and rank-infeasible orthogonal support faces are explicitly below bar.
8. **ICLR/program bar not crossed:** at least two nonroutine obligations remain, so formalization or paper work is not rationally justified.

## Why not the other terminal states

- not `DIRECT RESOLUTION OR COLLISION FOUND`: no same-object result was found;
- not any certified positive/transition state: no convergence/probability/runtime proof;
- not `CERTIFIED SUPERLINEAR ...`: no same-model stable obstruction/probability proof;
- not `NONTRIVIAL CORE-DYNAMICS SIGNAL`: the central dynamic inequality remains absent;
- not `HYPOTHESIS FALSIFIED`: finite losses continued to decrease and the 30-sweep grid cannot rule out polynomial-time convergence;
- not `ORTHOGONAL-PROXY RESULT NOT REPRESENTATIVE`: the proxy was qualitatively similar, but no proxy phase-transition theorem was obtained to transfer or reject.

## Implication for the COLT open problem

The open problem remains unresolved. K0 identifies a precise formulation of the gap: sequential ALS below quadratic width must rotate a dependent `k`-dimensional pair-feature span toward the `r` diagonal atoms while keeping all Gram inverses controlled. The project supplies no subquadratic theorem or superlinear lower bound.

## Scientific credit and preservation

- project theorem/obstruction/phase-transition credit: `0`;
- Idea, Program, abstract, paper: `0` active;
- ONEBIT-K0 remains closed with external-resolution-only status;
- FKS, SR-1, XOP-001, CFP-1, S3-P2, P1, Q1, Q3, and all historical kills/parks/collisions remain unchanged;
- no paper writing, full proof phase, algorithm modification, replacement hypothesis, or new kernel is authorized.

## Only next PI decision requested

`ACCEPT KERNEL INCONCLUSIVE AND CLOSE ALS-CORE-K0 — PARK WITHOUT CREDIT`.

Acceptance does not authorize reopening or a successor kernel.
