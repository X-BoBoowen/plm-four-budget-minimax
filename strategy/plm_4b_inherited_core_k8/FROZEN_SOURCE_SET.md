# Frozen K8 Primary-Source Set

Status: `FROZEN`; maximum primary-source count `6`.

Freeze time: `2026-08-23T20:31:11.2103391+08:00`.

## Slot rule

The set is frozen by six immutable lineage slots. A conditional slot may be
resolved only from an explicit theorem-proof dependency in an already active
slot. Resolution names the source; it does not create a new slot. Unused slots
remain empty. A seventh source is prohibited.

| Slot | Frozen identity rule | Activation condition |
|---|---|---|
| S1 | Gu, Yin, Cai, Fan (2026), *Optimally Taming Biases in Black-Box Models for Efficient Semiparametric Estimation*, arXiv:2606.06368 | Always active; official page, PDF, HTML, TeX/source bundle, supplements and explicitly linked author/conference copy count as one primary work. |
| S2 | The single most direct primary ancestor that Gu et al.'s proof actually invokes for the `ab` approximation-product lower | Activate only after the Gu proof/citation text identifies the dependency; no synonym-based substitution. |
| S3 | The single most direct primary ancestor that Gu et al.'s proof actually invokes for the `M=(s\wedge t)^2` common-stochastic/sparse lower | Activate only after the Gu proof/citation text identifies the dependency; no synonym-based substitution. |
| S4 | First proof dependency of S2 or S3 that is indispensable to reconstruct the cited lower | Activate only if the active ancestor explicitly invokes it for the relevant proof. |
| S5 | Second indispensable proof dependency in that same closed lineage | Same condition; empty unless required. |
| S6 | Third indispensable proof dependency in that same closed lineage | Same condition; empty unless required. |

## Candidate resolver whitelist

The following are candidates, not automatically active sources:

- Balakrishnan--Kennedy--Wasserman, *The Fundamental Limits of
  Structure-Agnostic Functional Estimation*, arXiv:2305.04116;
- Jin--Syrgkanis work cited by the active proof lineage;
- Jin--Mackey--Syrgkanis, *It's Hard to Be Normal*, arXiv:2507.02275;
- Jin--Syrgkanis, *Sharp Structure-Agnostic Lower Bounds for General Linear
  Functional Estimation*, arXiv:2512.17341;
- Gu, *Open Problem: Structure-Agnostic Minimax Risk for Partial Linear
  Model*, COLT 2025.

The whitelist prevents opportunistic broadening. A candidate enters only by
the corresponding slot rule. Motivation, related-work proximity, or a search
hit is insufficient.

## Retrieval boundary

For each active source, retrieve only official primary records and files
needed to expose the theorem, proof, hard class, raw laws, divergence/testing
argument, or exact cited dependency. Author/conference materials are allowed
only when the arXiv bundle lacks the promised proof and the link is explicit.
No general web novelty search is authorized.

