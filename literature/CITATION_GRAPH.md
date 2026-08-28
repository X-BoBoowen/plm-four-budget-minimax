# Citation Graph and Search Routes

Audit date: 2026-08-08. Edges are formulation/citation routes actually inspected; `NO CLOSING EDGE FOUND` means only that the recorded search produced none.

| Gap | Backward anchors | Forward / author-lineage checks | Cross-community formulation routes | Result |
|---|---|---|---|---|
| G01 | Akyürek 2022; Bai 2023; empirical Bayes/meta-learning | Lu--Yu 2025; Goddard et al. ICML 2025; Wakayama--Suzuki 2026 | environment shift; OOD meta-learning; algorithm selection | Dense adjacent graph; residual demoted |
| G02 | noisy ranking; best-of-$N$; compute allocation | Di et al. arXiv 2510.03199 / ICLR 2026 is the decisive version edge | ranking-and-selection; noisy reward maximization; budgeted search | Direct theorem collision |
| G03 | Gresele 2019; Zimmermann 2021; Daunhawer 2023 | Lyu--Fu 2022; Sun et al. NeurIPS 2025; Nelson et al. ICLR 2026; Han et al. 2026 | nonlinear ICA; errors-in-variables; perturbation stability; multiview CCA | Constituent axes already theorem-covered |
| G04 | NTK; lazy training; Woodworth 2020; Yang--Hu 2021 | Bordelon--Pehlevan 2023; Ben Arous et al. 2025; Girardin et al. 2026 | random-matrix double scaling; teacher--student dynamics; finite-size corrections | Direct joint-scaling collision |
| G05 | Song 2021; Chen 2022; Lipman 2023; Albergo et al. 2023 | Potaptchik et al. 2025; Pi et al. ICML 2026; Damsholt et al. 2026 | stochastic interpolants; probability-flow ODE; SDE/ODE numerical complexity | Residual is normalization, not a distinct result |
| G06 | ACI; beyond exchangeability; CRC; Gibbs--Candès 2022 | Zecchin ISIT 2025; Hu ICLR 2026; Liang--Ren--Chen 2026; Zhou et al. 2026 | online calibration/OCO; selective prediction; drift; audit models | Four mandated branches inspected; residual killed |
| G07 | Munos 2005; Munos--Szepesvári 2008; Zanette et al. 2020/2021; Uehara--Sun 2022; Xie et al. 2021; Foster et al. 2022; Zhan et al. 2022 | Google Scholar union: 7 indexed works, 6 verified citations, 1 false positive; OpenAlex: 0; OpenCitations: 0; Golowich/Moitra author lineages checked | approximate DP/FVI; low IBE; restricted closedness; misspecified offline RL; $Q^\star$ partial coverage; optimal-policy concentrability | `NO CLOSING EDGE FOUND`; Phase 1.6 saturation met; `SURVIVE-TO-IDEA-GENERATION` |
| G08 | Shumailov 2023; Dohmatob 2024; Gerstgrasser 2024 | Feng et al. ICLR 2025; Fu et al. NeurIPS 2025; Yi et al. 2025 | robust contamination; sequential filtering; distribution recursions | Verification/long-run boundary directly covered |
| G09 | DPO; Azar et al. 2023; Chen et al. 2024 | Cho et al. ICML 2025; Tse et al. RLJ 2025 | discrete choice; contextual dueling; off-policy evaluation; partial identification | Only a three-failure conjunction remains |

## Version and venue edges requiring care

- Golowich--Moitra: arXiv 2406.11686 → *Reinforcement Learning Journal* 1 (2024), 302--341 → presented at RLC 2024.
- Di et al.: arXiv 2510.03199 → ICLR 2026 conference paper/poster.
- Zecchin et al.: arXiv 2501.11413 → ISIT 2025 proceedings, DOI 10.1109/ISIT63088.2025.11195484.
- Hu et al.: arXiv 2512.07770 → ICLR 2026 conference paper/poster.
- Liang et al. 2602.16537 and Zhou et al. 2606.14909 remain arXiv preprints as checked on 2026-08-08.

## Access and coverage limits

OpenReview PDF endpoints intermittently returned challenge pages; official forum metadata, arXiv copies and proceedings pages were used where possible. For G07, Semantic Scholar returned 429/403 and Internet Archive Scholar was rate-limited; Google Scholar, OpenAlex and OpenCitations succeeded, while DBLP/official venue/exact-title/full-text routes provided independent compensation. The result is a defensible saturation claim, not an absolute nonexistence claim. See `audits/G07_SEARCH_PROTOCOL.md`, `audits/G07_FORWARD_CITATIONS.md` and `audits/G07_THEOREM_EQUIVALENCE.md`.
