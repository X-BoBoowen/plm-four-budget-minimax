# JDP-B1-FORMULATION-A0 Sequential Fatal-Gate Results

Status: `COMPLETE`  
Rule: first `FAIL` stops the fork; later gates are `NOT REACHED`.

## 1. JDP-B1-FU

| Gate | Result | Evidence |
|---|---|---|
| 1. Exact source typing | **FAIL** | The official note omits action/parameter norm scales, finite reward sensitivity, privacy ranges and a unique adversary quantifier. Its JDP output is future-only, while the frozen protocol says all actions except the current action. The literal inf--sup is infinite at `T=1,d=1,K=2`. |
| 2. Complete quantifiers | `NOT REACHED` | Sequential stop. |
| 3. Nonvacuous regime | `NOT REACHED` | Sequential stop. |
| 4. No hidden oracle | `NOT REACHED` | Sequential stop. |
| 5. No known contradiction | `NOT REACHED` | Sequential stop. |
| 6. No direct collision | `NOT REACHED` | Baseline comparison is diagnostic only. |
| 7. Finite falsifiable lemma | `NOT REACHED` | Diagnostic `L_U` is finite but bundles obligations. |
| 8. Exactly one new bridge | `NOT REACHED` | Off-gate DAG counts at least two, and three with pure DP. |
| 9. Assumption realism | `NOT REACHED` | Sequential stop. |
| 10. Beyond constants/polylogs | `NOT REACHED` | Sequential stop. |
| 11. Tightness story | `NOT REACHED` | Sequential stop. |
| 12. ICLR paper floor | `NOT REACHED` | Sequential stop. |

Disposition:

`KILL JDP-B1-FU AT FATAL GATE 1 — SOURCE MODEL CANNOT TYPE THE TARGET`.

## 2. JDP-B1-FL

| Gate | Result | Evidence |
|---|---|---|
| 1. Exact source typing | **FAIL** | The same missing scale/sensitivity/range/adversary fields prevent a finite source minimax lower. The protocol output convention also differs from the official future-only definition. The conditional hard family uses an unauthorized unit-norm completion. |
| 2. Complete quantifiers | `NOT REACHED` | Sequential stop. |
| 3. Nonvacuous regime | `NOT REACHED` | Sequential stop. |
| 4. No hidden oracle | `NOT REACHED` | Sequential stop. |
| 5. No known contradiction | `NOT REACHED` | Sequential stop. |
| 6. No direct collision | `NOT REACHED` | Baseline comparison is diagnostic only. |
| 7. Finite falsifiable lemma | `NOT REACHED` | Conditional `L_L` is finite, but not source-admitted. |
| 8. Exactly one new bridge | `NOT REACHED` | Off-gate DAG conditionally counts one direct transcript bridge; this cannot repair Gate 1. |
| 9. Assumption realism | `NOT REACHED` | Sequential stop. |
| 10. Beyond constants/polylogs | `NOT REACHED` | Sequential stop. |
| 11. Tightness story | `NOT REACHED` | Sequential stop. |
| 12. ICLR paper floor | `NOT REACHED` | Sequential stop. |

Disposition:

`KILL JDP-B1-FL AT FATAL GATE 1 — SOURCE MODEL CANNOT TYPE THE TARGET`.

## 3. Why this is not a discretionary narrowing

The audit does not choose a weaker stochastic model, public contexts, bounded
special action sets, a covariance condition, or an adaptive adversary. It
instead refuses to add the missing normalizations and privacy semantics after
the fact. The one-round scale witness proves that some completion is logically
necessary before the requested finite rates have a truth value.

The protocol itself is left byte-identical. Its baseline clause is not amended
after observing the mandatory sources. The mismatch is the outcome of Gate 1,
which exists precisely to stop result-driven model repair.

## 4. Off-gate scientific diagnostics

These findings do not alter the sequential gate results:

- conditional FU requires a new private mechanism/utility result and a new
  arbitrary-design confidence/width result; it is multiple-bridge;
- conditional FL can be written around one direct finite transcript lemma and
  an elementary regret identity, but its hard family has a credible phased-
  privacy falsifier route;
- no baseline theorem is a direct same-interface collision;
- no search non-hit receives novelty credit.

## 5. Parent consequence

Neither fork reaches the selector. The entire admitted parent closes at
formulation audit because the authorized source-exact theorem class cannot be
specified from the controlling source and frozen protocol without changing a
material interface.

Controlling terminal category: `Terminal C`.
