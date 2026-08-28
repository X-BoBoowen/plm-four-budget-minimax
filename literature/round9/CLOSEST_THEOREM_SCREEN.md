# Phase 1R9 Pre-Signal Closest-Theorem Screen

Status: `FROZEN — FIELD MAP ONLY`

This is the permitted Pass 1 collision screen. It maps input/access, target, assumptions, quantifiers, and conclusion. It does not perform a full S1 review, paper-floor audit, novelty claim, or descriptor-level search.

| Lead | Closest primary result | Input/access comparison | Target comparison | Assumptions/quantifiers | Conclusion overlap | Pre-signal disposition |
|---|---|---|---|---|---|---|
| `R9-S01` | Huang et al. 2022, §§2.1–2.3 | Planted text is queried through TTS audio; only top-1 transcript is observed | Per-record/aggregate memorization | Controlled insertion, TTS/noise intervention; empirical finite models | Directly demonstrates a transcript-only audit in ASR | `INTERFACE WARNING — AUDIO/TTS IS NOT FROZEN TEXT-ONLY ACCESS` |
| `R9-S02` | Panda et al. 2025, §§3.2, 4.1–4.2 | Canary audit but informative statistics use losses/log-probabilities or substitutes | Empirical DP lower bound | Controlled canaries and finite audit confidence | Direct coverage of LLM canary privacy auditing | `ACCESS WARNING — SCORE AVAILABILITY MUST NOT BE SMUGGLED IN` |
| `R9-S03` | Zhou et al. 2022, §§3.1–3.3 | Learned router and selected experts; no free unexecuted-expert outcomes | Capacity-feasible assignment plus task quality | Per-batch capacity and empirical training | Exact load balancing by expert choice already supplied | `STANDARDNESS/COLLISION WARNING FOR MATCHING OR LP-ONLY OBJECTS` |
| `R9-S04` | Chen et al. 2026, §3.1 | Router probabilities and EMA state | Population utilization balance plus task training | Convex symmetric potential; optimization identity | Population balancing, duality, and online update already supplied | `DIRECT COLLISION FOR NEW-POTENTIAL OR DUALITY-ONLY OBJECTS` |
| `R9-S05` | Veličković et al. 2022, §§4.3–4.4 | Fixed algorithm, typed trajectories/hints, finite sizes | Output accuracy under 16→64 size shift | Empirical benchmark protocol | Source establishes phenomenon and interface, not a universal theorem | `OPEN AT OBJECT LEVEL; SINGLE-SIZE METRIC WARNING` |
| `R9-S06` | Wittig et al. 2026, Theorems 4/84 and task refinements | Small supervised graphs, fixed MPNN/regularizer | Arbitrary-size algorithm approximation | Finite Lipschitz class and aggregation-specific conditions | Broad sufficient theory plus impossibilities already supplied | `HIGH DIRECT-COLLISION RISK FOR GENERIC CHARACTERIZATION` |
| `R9-S07` | Wen et al. 2025/2026, Eq. (4), Theorem IV.1 | Task-indexed datasets and replay exemplars | Aggregate generalization/memory compression | i.i.d. within tasks; information quantities | Formal replay bounds already supplied | `FORMULATION MISMATCH — TASK-FREE ORDER/RETENTION NOT COVERED AS STATED` |
| `R9-S08` | Friedman and Meir 2026 | Exemplar-free task sequence | Forgetting bound | Task-indexed, theorem-specific posterior/loss | Current direct forgetting bounds, but without replay | `ADJACENT; NOT SAME NATIVE ACCESS` |

## Freeze conclusion

No lead receives novelty credit. `R9-S03`, `R9-S04`, and `R9-S06` create especially strong standardness/direct-collision barriers for any downstream Object that merely restates their supplied mathematical objects. `R9-S01`, `R9-S02`, and `R9-S07` carry native-interface mismatches that must be resolved or closed during exact Object construction.

