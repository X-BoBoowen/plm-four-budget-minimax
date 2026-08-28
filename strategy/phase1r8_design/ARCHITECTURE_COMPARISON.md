# Phase 1R8 Lexicographic Architecture Comparison

**Decision method:** strict lexicographic comparison under the order frozen in
`DESIGN_PROTOCOL.md`.  Scores are diagnostic only; they are not averaged.

Legend: `++` strong, `+` adequate, `0` conditional, `-` weak, `--` fatal.

| Frozen criterion, in order | A | B | C | D |
|---|---:|---:|---:|---:|
| 1. Historical non-reopening | `-` | `+` | `0` | `++` |
| 2. Native-object fidelity | `-` | `++` | `0` | `++` |
| 3. Drift resistance | `--` | `+` | `-` | `++` |
| 4. Early fatal-gate control | `0` | `+` | `0` | `++` |
| 5. Unknown-proof-structure false-negative control | `0` | `++` | `-` | `++` |
| 6. Single-probe decision value | `0` | `+` | `0` | `++` |
| 7. Bounded investment | `+` | `+` | `+` | `++` |
| 8. Auditability | `-` | `+` | `+` | `++` |
| 9. Breadth without quota Goodharting | `+` | `+` | `--` | `+` |
| 10. Low-compute fit | `++` | `+` | `++` | `+` |

## Lexicographic elimination

### Criterion 1 — historical non-reopening

A loses to B and D because a single mutable record cannot reliably distinguish
a new native problem from a renamed descendant.  C can cite a new source while
still reopening an old mathematical object; explicit-open wording supplies no
historical distinction.  B is adequate.  D is strongest because the exclusion
manifest is frozen before source sampling and the later eight-axis comparison
is attached to immutable parent hashes.

No later speed or compute advantage can rescue A or C after this earlier loss.

### Criteria 2 and 3 — fidelity and drift

B and D both preserve the native problem before uncertainty extraction.  D
strictly improves drift resistance: sources, Object Cards, Uncertainty Cards
and eligibility audits are separate artifacts, parent hashes are inherited,
and material amendments close rather than rewrite a record.  B's procedural
independence alone does not make a parent replacement observable.

The comparison therefore terminates in favor of D at criterion 3.  Criteria
4–10 are confirming checks, not compensating scores.

## Why D is not bureaucracy for its own sake

The additional barriers correspond exactly to documented historical failure
modes: renamed revival, paper-first object construction, local-result claim
inflation, post-hoc centrality and silent replacement.  D does not require a
full novelty lineage, target theorem, proof kernel or paper audit before a
signal.  Its added artifacts are small, deterministic governance records.

## Architecture decision

`D — BARRIERED TWO-PASS INDEPENDENT INTAKE` is selected for the proposed Phase
1R8 specification.

This is a design decision only.  It does not authorize source sampling or any
future pass.
