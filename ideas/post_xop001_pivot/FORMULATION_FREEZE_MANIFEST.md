# CFP-1 simultaneous formulation-freeze manifest

Freeze time: `2026-08-10T16:27:53.9389412+08:00`  
Freeze status: `FROZEN BEFORE COLLISION DISPOSITIONS`  
Observation state: primary-source reconstruction completed; no candidate-specific fatal-gate or collision verdict had been assigned  
Governing protocol: `strategy/post_xop001_pivot/PIVOT_PROTOCOL.md`

## Exhaustive slot list

Exactly three and only three formulations are frozen:

1. `CFP-1A — Finite-projection blindness`
2. `CFP-1B — Regularity-constrained approximate Gaussianization`
3. `CFP-1C — Penalty/sample/projection complexity phase transition`

The full definitions, access models, quantifiers, target theorems, and kill conditions are in `CANDIDATE_CARDS.md`, created in the same freeze operation as this manifest. No candidate may be replaced, renamed into a new scientific object, or repaired by changing its metric, access order, instance class, or quantifiers after collision evidence is observed.

## Common native statistic

For a representation \(h(X)\in\mathbb R^m\), directions \(u_j\in S^{m-1}\), batch size \(N\), and the LeJEPA grid \(Q=\operatorname{linspace}(-5,5,17)\), the practical normalized statistic is

\[
\widehat R_{N,M,Q}(h)=\frac1M\sum_{j=1}^{M}\sum_{\ell=1}^{17}
q_\ell e^{-t_\ell^2/2}
\left|\frac1N\sum_{i=1}^{N}e^{it_\ell u_j^\top h(X_i)}-e^{-t_\ell^2/2}\right|^2.
\]

The implementation multiplies this quantity by the global batch size. Candidate cards must state explicitly if they use its population-in-\(X\), expectation-over-direction, or fully empirical form. Continuous Epps--Pulley or kernel expressions may be used only where a proved identity or a separately stated approximation obligation connects them to this native statistic.

## Freeze constraints

- Every theorem target is `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED` at freeze.
- Search non-hit cannot advance a candidate.
- A fatal gate kills immediately; no replacement is generated.
- The freeze itself creates no Idea, Program, theorem, proof, experiment, kernel, paper, survivor, or scientific credit.
- Amendments are append-only and must record time, reason, and observation state. No amendment was made at freeze.
