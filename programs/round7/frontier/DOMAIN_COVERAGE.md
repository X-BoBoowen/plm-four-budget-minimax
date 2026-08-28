# Round-7 Domain and Venue Coverage

**Mapping date:** 2026-08-09 (Asia/Shanghai).  **Literature cutoff:**
2026-08-09.  This is a coverage record, not a survivor allocation rule.

## Coverage result

Fourteen substantively different domains were inspected.  Twelve yielded a
source-supported tension record and two were retained only as collision context.
The eight-domain minimum is therefore met without treating neighboring labels as
separate domains.

| Domain | Native interface inspected | Current primary anchors | R7 outcome |
|---|---|---|---|
| Guided diffusion / flow matching | unconditional and conditional scores or a source sampler; continuous-time vector field | Chidambaram et al. (NeurIPS 2024); Source-Guided Flow Matching (ICLR 2026) | access mismatch, closed |
| Transformer / categorical ICL | labeled demonstrations, finite-token attention/MLP architecture | exact categorical-gradient submission (ICLR 2026); Tong et al. (ICLR 2025); trained-transformer lineage (JMLR 2024) | access/architecture mismatch, closed |
| Feature learning / implicit bias | training samples, initialized network, specified first-order optimizer | ICML 2025; AISTATS 2025; JMLR 2026 | historical optimizer-scaling reopening, closed |
| Algorithm-dependent generalization | sample blocks, data-dependent prior/posterior, expected or high-probability risk | Frey--Zhu--Gastpar (ICLR 2026); JMLR 2025 stability lineage | direct negative collision, closed |
| Risk-sensitive imitation / decision making | demonstration trajectories; Markov or history-dependent policy | return-distribution matching (ICLR 2026); OCE RL (NeurIPS 2025) | historical minimal-history reopening, closed |
| Selective prediction under shift | source-labeled and target-unlabeled samples, abstention rule | Selective Omniprediction (NeurIPS 2025); likelihood-ratio shift submission (ICLR 2026) | nonobservable object, closed |
| Graph representation learning | graph/Laplacian, permutation-equivariant encoder | Huang et al. (ICLR 2024) | direct stability--expressivity collision, closed |
| Sequential abstention | online labeled stream with unknown clean marginal and clean-label adaptive injections | Goel et al. (NeurIPS 2023); Yu--Blanchard (COLT 2026); Edelman--Goel (2026) | `R7-G02`, survivor |
| Differentially private learning | finite concept class, labeled sample, approximate-DP learner | Nissim--Stemmer--Tsfadia (COLT 2026); DP online update (ALT 2026) | nonrepresentative microcosm / paper-floor closes |
| Exact learning--unlearning memory | initial labeled set, central state, arbitrary exact deletions | Ghoroi et al. (COLT 2023); Cherapanamjeri et al. (COLT 2025); ICML 2025 neighboring models | `R7-G01`, survivor |
| Data-mixture scaling | source-mixture allocation and capacity-constrained learner | phase-transition paper (NeurIPS 2025); ICL mixture paper (NeurIPS 2025) | multiple-breakthrough close |
| Foundation-model test-time computation | internal reasoning tokens, verifier access, or environment interaction | Setlur et al. (ICML 2025); Thinking versus Doing (NeurIPS 2025) | false tension / access mismatch |
| Strategic online learning | payoff feedback in general games versus structured mechanism classes | computational intractability (COLT 2025); strategyproof learning with advice (ALT 2025) | false tension / problem-class mismatch |
| Privacy / online experts | expert advice, approximate-DP continual releases | ALT 2026 improved regret result | below paper-theorem floor |

## Venue audit

The mapping directly inspected relevant primary papers from ICLR 2024--2026,
NeurIPS 2023--2025 (including the requested 2024--2025 window), ICML
2024--2025 within the requested 2024--2026 window, COLT 2023/2025/2026, ALT
2025/2026, AISTATS 2025, and JMLR 2024--2026.  Current arXiv was searched
through the cutoff date, including February--July 2026 postings.  An official
ICML-2026 theory page was not recoverable from the indexed venue endpoint; no
claim or survivor depends on an inaccessible ICML-2026 item.

## Breadth audit

- The two survivors do not split a common family: one concerns stored state
  under exact deletions; the other concerns feedback under adaptive injections.
- No Round-6 optimizer/scaling, neural-collapse, recursive-verifier, TTA,
  merging, LoRA, SAE, performative-rank, neural-operator, conformal,
  weak-to-strong or IRM seed was counted as new coverage.
- Counts are coverage counts only.  They supply no novelty, feasibility or
  selection credit.
