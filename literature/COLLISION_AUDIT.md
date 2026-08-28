# Phase 1.5 Formulation-Level Collision Audit with Phase 1.6 G07 Terminal Supersession

Audit date: 2026-08-08. Scope: literature adjudication only; no idea, theorem, proof, experiment, or paper drafting was performed. Relations use the dictionary in `FORMULATION_DICTIONARY.md`; evidence is in `audits/G01.md`–`G09.md`.

## Final disposition board

| Gap | Disposition | Decisive collision / reason | Confidence |
|---|---|---|---|
| G01 | `DEMOTE` | Bai's explicit algorithm selector, Lu--Yu's learned cross-task prior, Wakayama--Suzuki's finite-sample Bayes gap and Goddard et al.'s OOD task phase diagram leave only a finite-capacity, trained-selector-plus-prior-shift conjunction. Plausibly open, but incremental/crowded. | medium-high |
| G02 | `CLOSED/KILL` | Di et al., ICLR 2026, prove constant-regret failures of voting, non-monotone/degrading best-of-$N$ behavior, a scaling-monotone Best-of-Majority upper bound and matching minimax lower bound under reward-model error. | high |
| G03 | `CLOSED/KILL` | Lyu--Fu give finite-sample nonlinear-ICA identifiability; Sun et al. give misalignment failure/filtering recovery; Nelson et al. formalize near-identifiability; Han et al. give finite-sample nonlinear multiview subspace recovery. The residual is a four-axis conjunction. | high |
| G04 | `CLOSED/KILL` | Ben Arous et al. jointly analyze width, online samples, step size, time and prediction risk for quadratic networks; Girardin et al. give a width--data generalization phase diagram. Extra initialization detail is model-specific stacking. | high |
| G05 | `CLOSED/KILL` | Stochastic interpolants place flows and diffusions on a common density path; sharp manifold diffusion and near-minimax manifold flow results cover the substantive statistical question. A remaining common-oracle normalization is bookkeeping rather than an ICLR-scale theorem gap. | medium-high |
| G06 | `CLOSED/KILL` | The four mandated papers separately cover weighted-CRC informativeness, online quantile-loss/coverage regret, matching minimax training-conditional regret, and audited unknown-shift conditional coverage. Literal set-size plus decision-induced feedback survives only by artificial stacking. | high |
| G07 | `SURVIVE-TO-IDEA-GENERATION` | Phase 1.6 reached defensible citation/formulation saturation, found no closing theorem, and verified structural upper/lower proof obstacles plus ICLR-scale research value under the unchanged anchor assumptions. | high on source/mapping; medium-high on defensible absence |
| G08 | `CLOSED/KILL` | ICLR 2025 and NeurIPS 2025 works give verification conditions and finite-sample collapse prevention; Yi et al. give exact one-step bias--variance and long-run contraction. Adding a tail functional and adaptive verifier is artificial stacking. | high |
| G09 | `CLOSED/KILL` | General-link preference theory, policy-labeled likelihood correction, contextual-dueling regret under adversarial feedback and high-confidence policy improvement cover the constituent failures. Joint link+logging+support misspecification is a manufactured conjunction. | medium-high |

**Current count:** 1 survivor; 7 `CLOSED/KILL`; 1 `DEMOTE`; 0 unresolved holds.

## Ten-gate adjudication

| Gap | Precise | Current theorem comparison | Non-routine delta | Natural assumptions | Structural result | ML consequence | CPU | ICLR relevance | No equivalent found | Evidence sufficient | Outcome |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| G01 | yes | yes | no | partial | partial | yes | yes | partial | partial | yes | `DEMOTE` |
| G02 | yes | yes | no | yes | already proved | yes | yes | already published | no | yes | `CLOSED/KILL` |
| G03 | yes | yes | no | no | already fragmented | yes | yes | crowded | no | yes | `CLOSED/KILL` |
| G04 | yes | yes | no | partial | already proved | yes | partial | crowded | no | yes | `CLOSED/KILL` |
| G05 | yes | yes | no | partial | no | partial | yes | no | no | yes | `CLOSED/KILL` |
| G06 | yes | yes | no | no | partial | yes | yes | partial | no | yes | `CLOSED/KILL` |
| G07 | yes | yes | yes | yes | yes | yes | yes | yes | yes | **yes** | `SURVIVE-TO-IDEA-GENERATION` |
| G08 | yes | yes | no | no | already proved | yes | yes | crowded | no | yes | `CLOSED/KILL` |
| G09 | yes | yes | no | no | fragmented | yes | yes | partial | no | yes | `CLOSED/KILL` |

After the Phase 1.6 terminal audit, G07 passes all ten gates. No other row is reopened or changed.

## Special correction: G06

The Phase 1 `medium` confidence is retracted permanently. Zecchin et al. prove static weighted-CRC reliability and a high-probability inefficiency bound under bounded likelihood ratio; Hu et al. prove dynamic quantile-loss regret and coverage/error bounds online; Liang--Ren--Chen prove matching minimax training-conditional coverage-error regret rates under change points/drift, including adaptive-score stability; Zhou et al. prove audited group-conditional coverage under unknown target shift. These theorems are not pairwise equivalent, and Liang's regret is **not literal set size**. But the proposed residual needs decision-induced feedback, literal size, and special set restrictions simultaneously. That is precisely the audit's artificial-residual kill condition.

## Special correction: G07

The formal record is *Reinforcement Learning Journal*, volume 1 (2024), pages 302--341, presented at RLC 2024; arXiv 2406.11686 is the manuscript identity, not the venue status. The restored source uses a finite-horizon linear-$Q$ MDP, inherent Bellman error in Assumption 2.1, adaptive offline tuples in Assumption 2.3, and $C_{D,\pi}$ in Definition 2.2. Theorem 3.1 gives a polynomial-time upper bound with leading $\sqrt{\varepsilon_{BE}}(H+C_{D,\pi^*})$ behavior; Theorem 4.1 gives a matching lower bound but its comparator $\pi^*$ is not optimal.

Phase 1.6 supersedes the former hold. Three successful citation-index routes plus compensated failures yielded a complete seven-work index union; all works and all possible closing neighbors were theorem-checked. Cross-formulation normalization found no equivalent result. The upper square root comes from a smoothing derivative loss and never uses comparator optimality; the lower comparator is nonoptimal precisely because coverage is confined to a feature direction ignored by the true optimum. Five reviewer roles and nine reject attacks found a viable structural ICLR story under either exact answer branch, with high technical risk but no need to strengthen the assumptions.

## Phase decision

**G07 TERMINAL DECISION: `SURVIVE-TO-IDEA-GENERATION`.** The collision-audit bottleneck is closed. A subsequent round may enter controlled Idea Generation around G07, but Phase 1.6 itself performed no idea, candidate theorem, proof, experiment or manuscript work.
