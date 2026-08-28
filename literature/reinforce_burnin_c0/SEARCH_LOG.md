# RBF-C0 Search Log

## Frozen boundary

- Protocol freeze: `2026-08-11T16:56:39.0635793+08:00`.
- Protocol SHA-256:
  `01B01FC718F76096BB7CD3BF4D9641346C068F1F99372406D9B32837AE74E1EC`.
- Search started only after the protocol hash was appended to
  `DECISION_LOG.md`.
- Scope: exact REINFORCE burn-in lineage; no general RL frontier search.
- Successful independent-primary-paper cap: `10`; used: `9`.
- Route cap: at most `2` per paper; no paper exceeded it.

## Frozen semantic queries and outcomes

| ID | Exact frozen semantics | Outcome |
|---|---|---|
| Q01 | `"REINFORCE Converges to Optimal Policies with Any Learning Rate" Robertson full paper appendix` | Official NeurIPS 2025 paper and Appendix E read successfully. |
| Q02 | `"Beyond Stationarity: Convergence Analysis of Stochastic Softmax Policy Gradient Methods" full paper` | OpenReview PDF route challenged; arXiv full text succeeded. |
| Q03 | `"Beyond Softmax and Entropy" "f-SoftArgmax" coupled regularization full paper` | arXiv full text of the ICLR 2026 paper succeeded. |
| Q04 | `"On the Global Convergence Rates of Softmax Policy Gradient Methods" full paper` | Official PMLR full text succeeded. |
| Q05 | `"Softmax Policy Gradient Methods Can Take Exponential Time to Converge" full paper` | PMLR extended abstract and arXiv full version succeeded; counted as one paper. |
| Q06 | `"Towards Principled, Practical Policy Gradient for Bandits and Tabular MDPs" full paper` | Official RLJ/RLC full text succeeded. |
| Q07 | `Robertson REINFORCE arbitrary learning rate stochastic gradient bandit ancestor theorem` | Located and read “Stochastic Gradient Succeeds for Bandits” and “Small Steps No More.” |
| Q08 | `Robertson REINFORCE nonstationary softmax bandit stopping time ancestor theorem` | Confirmed Robertson's direct use of the two bandit ancestors and located Zhang et al.'s high-probability REINFORCE lineage. |
| Q09 | `"REINFORCE Converges to Optimal Policies with Any Learning Rate" cited by` | Visible citation index reported zero citations; no material forward primary full text was located. This earns no novelty credit. |
| Q10 | `unmodified REINFORCE constant learning rate high probability finite sample burn-in tabular MDP` | Returned adjacent algorithms/schedules, not a theorem-level direct match within the frozen full texts. Search non-hit earns no credit. |
| Q11 | `stochastic softmax policy gradient arbitrary constant step size quantitative exploration burn-in` | Located arbitrary-rate qualitative bandit/MDP results and small-step quantitative results; no direct explicit arbitrary-rate burn-in theorem was read. |
| Q12 | `finite-horizon tabular REINFORCE parameter explicit stopping time average suboptimality` | Located Klein's finite-horizon sampled analysis and Robertson Appendix E; their algorithm/step/probability fields differ. |

All twelve frozen semantics were executed. No query was reassigned or
broadened after results were observed.

## Retrieval-route accounting

| Paper | Route 1 | Route 2 | Final status |
|---|---|---|---|
| Robertson et al. 2025 | Official NeurIPS PDF: success | Not used | Success paper 1 |
| Klein et al. 2024 | OpenReview PDF: browser challenge/failure | arXiv PDF: success | Success paper 2 |
| Labbi et al. 2026 | arXiv PDF: success | Not used | Success paper 3 |
| Mei et al. 2020 | Official PMLR PDF: success | Not used | Success paper 4 |
| Li et al. 2021 | PMLR extended abstract: success | arXiv full version: success | Success paper 5; versions count once |
| Lu et al. 2024 | Official RLJ/RLC PDF: success | Not used | Success paper 6 |
| Mei et al., “Small Steps No More” | OpenReview PDF: browser challenge/failure | Official NeurIPS PDF: success | Success paper 7 |
| Mei et al., “Stochastic Gradient Succeeds” | arXiv PDF: success | Not used | Success paper 8 |
| Zhang et al., “Sample Efficient Reinforcement Learning with REINFORCE” | arXiv PDF: success | Not used | Success paper 9 |

The two access challenges are logged failures and consume their respective
first routes, but not the successful-paper quota. No tenth paper was opened
because the mandatory lineage was already reconstructable; the maximum was
not treated as a quota.

## Forward-citation accounting

The exact-title citation query surfaced a Connected Papers record displaying
`0 Citations` on the execution date. Connected Papers explicitly describes
its graph as similarity-based, so this is locator evidence only. The ICLR 2026
Labbi full text contained no occurrence of “Robertson.” No primary forward
citation was successfully located; no conclusion of novelty or exhaustive
absence is drawn.

## Tool/access notes

- The locally available workspace did not contain a saved Robertson PDF, so
  the official proceedings copy was reopened.
- Local `rg` execution was unavailable in this environment; read-only local
  searches used PowerShell instead. This did not affect source evidence.
- No solver, experiment, enumeration, citation-manager write, or bibliography
  edit was performed.
