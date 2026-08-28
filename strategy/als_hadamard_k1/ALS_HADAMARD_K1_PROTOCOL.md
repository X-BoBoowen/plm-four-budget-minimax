# ALS-HADAMARD-K1 protocol

**Kernel:** `ALS-HADAMARD-K1 — BLOCK-HADAMARD POSITIVE-LOSS FIXED-MANIFOLD KNOCKOUT`  
**Freeze time:** `2026-08-10T19:13:37.1453484+08:00`  
**Status:** `FROZEN BEFORE K1 ALGEBRA / SEARCH / TESTS / CODE / COMPUTATION / STABILITY EVIDENCE`  
**Authorization attachment SHA-256:** `AF5B74AA1920E858E8CF15ED55CAAD0F1B22F8FBF0C6DA7EC5BCCCB235153276`

## 1. Authority and independence

The PI first orders the exact closure

> `ACCEPT KERNEL INCONCLUSIVE AND CLOSE ALS-CORE-K0 — PARK WITHOUT CREDIT`

and then independently authorizes this K1. K1 is not a K0 continuation, does
not modify K0's random-Gaussian question, and earns no inherited signal or
credit. K0 remains closed with zero theorem, phase-transition, obstruction,
Idea, Program, abstract, and paper credit.

The frozen K0 authority inputs were re-read before this file was written. Their
SHA-256 values are:

| Authority input | SHA-256 |
|---|---|
| `strategy/als_core_k0/ALS_CORE_PROTOCOL.md` | `00027DE689B87967D95FC3BCF50CA0720044F5F083481F1FD2FDAD6CFD901A97` |
| `theory/als_core/SOURCE_MODEL_FREEZE.md` | `50706F87694BC0BA590F4C543E4C77E0F1B93785D58431FFB02EA7C83CA87B77` |
| `theory/als_core/ALGORITHM_FREEZE.md` | `F39EE09FD200AD0522BC64612ABBCBAF8EF4934FAD6D29DC67FCB71EB70930CC` |
| `theory/als_core/PHASE_TRANSITION_TARGET.md` | `80463FFD645C4CF3B7A2DAD0CFE3F019309F996247B29A5A1561C186518DBEC6` |
| `strategy/als_core_k0/FINAL_DECISION.md` | `04F1B8231FC82D161774BF7D004190CD80EEE289B449B247FD36566C3BECFF0F` |
| pre-K1 `DECISION_LOG.md` | `681F65DDD8EA78C373DC8625D62A34C702DBFF0EC3BABE9CA0BD20C9764E47A9` |
| pre-K1 `PROJECT_STATE.md` | `9B02AAE56E15C56CE6F823C853E075A49B0B0BA90520B4A53E348B42064138E2` |
| pre-K1 `literature/references.bib` | `1D75CE4F701C2D28EADE6053C4F2A4F2E1AFD8CD93EAC99A5CCDFE494A03DB79` |

Unexplained authority or hash mismatch is terminal state 1.

## 2. Unique scientific question

The only question is whether the construction in Section 3 is a nonsingular
positive-loss fixed point of the frozen orthogonal-core sequential ALS map at
`k=Theta(r log r)`, and, if so, whether the associated fixed object is:

1. normally attracting;
2. transversely unstable; or
3. nonhyperbolic / unresolved after the authorized bounded audit.

The kernel does not prove random-initialization probability, random-Gaussian
transfer, a new ALS algorithm, a full theorem program, or a paper claim.

## 3. Immutable construction

- Target: `T_r = sum_{j=1}^r e_j tensor e_j tensor e_j`.
- Choose `b=4^m`, `m>=1`, and a fixed positive integer `L` with `L | b`.
- Put `ell=2^(b/L)`, `s=ell b`, `r=2s`, and `k=ell b^2=s b`.
- Partition the first `s` coordinates into `ell` disjoint blocks of size `b`.
- Let `H_b` be the normalized Walsh matrix with columns `h_a`.
- For each block `u` and `(a,c) in [b]^2`, freeze
  `q_{u,a,c}=embed_u(h_a)`,
  `r_{u,a,c}=embed_u(h_c)`, and
  `p_{u,a,c}=embed_u(h_a circ h_c)`.
- All coordinates outside the first `s` positions are zero.

The signs, Walsh columns, supports, block partition, scaling sequence, and
frame cannot be changed after an adverse result. A failed identity kills this
ID without repair or replacement.

## 4. Gate A — mandatory exact construction audit

Gate A precedes every new K1 literature search and every stability argument.
Each item requires a derivation independent of floating-point evidence.

### A1. Exact block reconstruction

For every block, prove or refute

`sum_{a,c} (h_a circ h_c) tensor h_a tensor h_c = sum_x e_x tensor e_x tensor e_x`.

### A2. Positive relative loss

Compute the full residual and prove or refute that the relative Frobenius loss
is exactly `1/sqrt(2)`.

### A3. Ordered pair-design Grams

With one explicit column ordering and all cross-block terms included, prove or
refute

- `(Q odot R)^T(Q odot R)=I_k`;
- `(P odot R)^T(P odot R)=b^(-1) I_k`;
- `(P odot Q)^T(P odot Q)=b^(-1) I_k`.

Here `odot` denotes the columnwise Kronecker/Khatri--Rao design. Every matrix
dimension and eigenvalue multiplicity must be reported.

### A4. Full sequential fixedness

Using exactly the frozen unique-solve order `P -> Q -> R`, verify all three
normal equations and all three nonsingular Grams. It is insufficient to show
only stationarity or one updated block.

### A5. Width scaling

Prove or refute

- `log_2 r = 1 + log_2 b + b/L`;
- `k/(r log_2 r) -> L/2`;
- any preselected constant multiple of `r log r` is realized by fixing `L`;
- `k=o(r^2)`.

### Gate-A terminal rule

Failure of any one of A1--A5 immediately produces

> `CONSTRUCTION FALSE — KILL ALS-HADAMARD-K1 WITHOUT REPAIR`

and forbids Gate B, Gate C, repair, sign changes, alternative Hadamard frames,
or replacement constructions.

## 5. Gate B — directed primary-source collision screen

Gate B runs only after all of Gate A is certified. It is bounded to the frozen
object and searches primary sources for:

- Hadamard/Fourier overcomplete CP decompositions;
- positive-loss nonsingular ALS fixed points or fixed manifolds;
- spurious CP stationary points/local minima;
- ALS swamps, degeneracy, and nonisolated fixed sets;
- block-coordinate stability around nonisolated minimizer manifolds;
- overparameterized tensor-factorization dynamics;
- orthogonal-tensor loss landscapes.

For every closest theorem, record source identity, version, theorem number,
algorithm/update order, objective, tensor model, rank/width regime,
nonsingularity assumptions, conclusion, and exact residual difference. Search
non-hit gives no novelty or truth credit. A direct same-object theorem is
terminal state 3 before Gate C.

## 6. Gate C — full stability audit

Gate C runs only after Gate A passes and Gate B finds no direct theorem-level
collision.

### C1. Domain and differentiability

Define the open domain on which all three sequential Gram matrices are
nonsingular. State the local Gram spectra and give an explicit neighborhood
where unique solves persist. Distinguish exact/certified bounds from floating
estimates.

### C2. Fixed object and tangent

Define the local fixed set and determine whether it is a smooth manifold at
the construction. Give its tangent space and dimensions. Separately classify:

- CP column scaling and permutation gauge;
- other exact-decomposition tangents;
- support-changing directions;
- cross-block mixing;
- missing-support directions;
- singular or nonintegrable infinitesimal flexes.

No unit eigenvalue may be called gauge without a corresponding local fixed
curve or a proved tangent characterization.

### C3. Complete one-sweep Jacobian

Derive the derivative of every unique-solve block update and compose them in
the exact order `P -> Q -> R`. Report the complete quotient/normal spectrum,
algebraic and geometric multiplicities, Jordan/center behavior, and any
sequential nonnormal growth. A selected invariant subspace is not a complete
stability result.

### C4. Stability classification

- **Normally attracting:** every non-tangent normal multiplier has modulus
  strictly below one and the fixed manifold/tangent identification is proved.
- **Transversely unstable:** provide an explicit non-gauge normal perturbation
  with multiplier of modulus greater than one or a certified nonlinear escape
  mechanism.
- **Nonhyperbolic:** a non-gauge or nonintegrable center/Jordan direction
  remains, or the normal/tangent decomposition is singular.
- **Unresolved:** the complete spectrum or tangent certification is not
  obtained within the frozen bounded audit.

### C5. Nonlinear basin bar

A basin claim additionally requires an explicit forward-invariant
neighborhood, nonsingularity of all three Grams for every iterate, quotient
contraction with a rate and radius, convergence to the fixed manifold, and a
strictly positive objective-separation statement. Linear normal attraction
alone is not a basin theorem.

## 7. Hostile falsifier priority

Before awarding attraction, attack in this order:

1. missing-coordinate perturbations;
2. cross-block mixing;
3. column scaling/cancellation beyond legitimate gauge;
4. loss of Gram rank or collapse of its minimum eigenvalue;
5. sequential nonnormal transient growth;
6. Jordan blocks and unexplained center directions;
7. nonlinear escape along a linearly flat direction.

Expansion must be tied to an explicit non-gauge transverse vector. Solver
failure, timeout, or a failed search is never a mathematical negative
certificate.

## 8. Computation protocol

Authorized computation is limited to:

- exact rational/symbolic `b=4` construction and Gram tests;
- exact or high-precision Jacobian checks;
- small Walsh-block matrices;
- certified interval enclosures if required;
- a few diagnostic perturbation trajectories after the analytic object is
  fixed.

Tests must be written and observed failing before implementation. They must
include a known feasible construction, a deliberately invalid construction,
rational-versus-floating agreement, residual reporting, Gram ordering, all
three sequential updates, and finite-difference-versus-analytic Jacobian
agreement. Automatic differentiation and numerical eigendecomposition are
cross-checks only. No K0 grid, broad simulation, GPU run, random-tensor
experiment, or post-hoc parameter sweep is authorized.

## 9. Evidence hierarchy and claim labels

From strongest to weakest:

1. exact symbolic proof with checked dimensions;
2. certified rational or interval bound;
3. high-precision computation with a stated error model;
4. ordinary floating diagnostic;
5. heuristic interpretation.

Every statement must carry the strongest label it actually earns. Numerical
non-hit cannot establish a universal inequality. Literature non-hit cannot
establish novelty. A fixed point cannot be described as an attractor without
the full normal and nonlinear obligations required by the claimed terminal.

## 10. Assumption and theorem-drift rules

The tensor, width sequence, factor frame, zero support, sequential unique-solve
ALS map, update order, unregularized objective, and positive-loss target are
immutable. Prohibited repairs include pseudoinverse substitution,
regularization, normalization, line search, orthogonalization, column
resampling, support injection, modified signs, a different block code, or a
different ALS variant. A random-Gaussian transfer statement is outside K1.

## 11. Artifact and update order

After this freeze, authorized outputs are confined to the K1 strategy, theory,
literature, validation, review, bibliography, decision-log, and project-state
paths named by the PI. No `paper/`, `main.tex`, abstract, Idea, Program,
proposal, or new algorithm artifact may be created.

`PROJECT_STATE.md` must be the final project file modified. Everything after
that update is read-only verification.

## 12. Exhaustive terminal states

Exactly one of the following must be used verbatim:

1. `AUTHORITY OR PROTOCOL FAILURE — STOP`
2. `CONSTRUCTION FALSE — KILL ALS-HADAMARD-K1 WITHOUT REPAIR`
3. `DIRECT THEOREM-LEVEL COLLISION — CLOSE WITHOUT PROJECT CREDIT`
4. `EXACT NONSINGULAR FIXED POINT ONLY; STABILITY UNRESOLVED — PARK WITHOUT CREDIT`
5. `FIXED MANIFOLD TRANSVERSELY UNSTABLE — CLOSE THIS OBSTRUCTION MECHANISM`
6. `NONHYPERBOLIC CORE — PARK WITHOUT ATTRACTOR CREDIT`
7. `CERTIFIED NORMALLY ATTRACTING ORTHOGONAL-CORE FIXED MANIFOLD — PROVISIONAL STRUCTURAL SIGNAL ONLY`
8. `CERTIFIED ORTHOGONAL-CORE BASIN — RANDOM-INIT PROBABILITY AND RANDOM-TENSOR TRANSFER UNPROVED`

No ordinary hold, partial success, replacement construction, or automatic next
phase is legal.

## 13. Amendment rule

This protocol is immutable after its SHA-256 is recorded in
`DECISION_LOG.md`. A necessary correction must be append-only, time-stamped,
state the reason, state which K1 algebra/search/test/computation results had
already been observed, and may not weaken a gate or alter the construction.

## 14. Freeze observation state

Observed before freeze: the PI authorization; the complete K0 authority chain;
the K0 terminal evidence and stored K0 validation; existing project history;
the pre-K1 bibliography. Not observed before freeze: any K1 construction
derivation, K1 theorem search result, K1 test, K1 source code, K1 computation,
K1 Jacobian, K1 spectrum, K1 perturbation trajectory, K1 collision verdict, or
K1 terminal scientific decision.
