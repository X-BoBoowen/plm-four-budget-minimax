> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# SR-1 External Open-Problem Red Team

## XOP-001 — fifteen adversarial attacks

| # | Attack | Finding |
|---:|---|---|
| 1 | The source does not actually call it open. | Rejected: Section 7 explicitly calls the interaction an important open problem. |
| 2 | SR-1 invented a new problem. | Not established: the two regimes and alternatives are source-listed; the restatement uses the existing objective. |
| 3 | The exact objective is undefined for `m\ne n`. | Rejected at intake level: replace the source's output dimension by its explicit `m`; alignment and `N(0,I_m)` remain defined. |
| 4 | “Superposition,” “collapse,” and “redundancy” lack formal definitions. | **Serious:** SR-1 may not define them. Any future kernel must operate on the unchanged optimizer set and test whether source language can be made consequential without added notions. |
| 5 | `m<n` is a routine spectral truncation. | Credible for the undercomplete branch; the retained paper-scale space depends mainly on whether the overcomplete branch is structurally nontrivial. |
| 6 | `m>n` is impossible under exact Gaussian output. | False for arbitrary measurable maps between non-atomic probability spaces, but that rebuttal exposes pathologies rather than useful geometry. |
| 7 | Arbitrary measurable encoders destroy dimensional meaning. | **Strongest attack:** measurable space isomorphisms can encode extra independent-looking coordinates. Adding continuity/smoothness/network restrictions would be theorem drift unless justified by the source. |
| 8 | A standard SFA theorem already solves it. | Current Q4 found adjacent spectral theory but no theorem matching Gaussian output plus mismatched dimension and arbitrary measurable encoders. Non-hit is only qualified. |
| 9 | Controlled-world identifiability (SRC-002) resolves it. | Rejected: SRC-002 keeps output and latent dimensions equal and changes the learning problem to action-conditioned prediction. |
| 10 | It revives F12 latent recovery. | Rejected: F12 required hidden semantic grouping; XOP-001 asks for optimizer characterization under a fully stated observable objective. |
| 11 | It secretly needs latent dimension `n`, which the learner does not know. | The problem studies consequences conditional on `m` versus true `n`; an algorithm to estimate `n` is not part of the source question and is not claimed. |
| 12 | There is no ML consequence beyond abstract identifiability. | The source directly links the interaction to JEPA output-width design, but a future audit must show more than a pathological characterization. |
| 13 | The result ceiling is one lemma. | Not yet fatal: two dimension regimes, optimizer structure, and the `m=n` boundary provide structural space; this is eligibility, not paper credit. |
| 14 | The 2026 preprint has too little follow-up time for reliable collision checking. | Sustained: unresolved status is qualified and fragile. A later author version could close or reformulate it quickly. |
| 15 | No bounded kernel can decide the central mechanism. | Not established: a finite-dimensional restriction of the same objective exists, but SR-1 deliberately does not design it. Future design must confront attacks 4, 5, and 7 first. |

### Area-Chair rejection sentence

“Under the paper's arbitrary-measurable encoder class, dimension mismatch is
dominated by measure-theoretic pathologies; once regularity is added, the work
answers a different, author-created problem.”

This objection is not resolved by SR-1. It is the decisive condition for any
future kernel-design approval.

## Killed-record checks

- **XOP-002:** reject because the source already lays out the classical
  Sturm--Liouville/SFA route; a rigorous write-up does not clear E6 or a
  paper-scale adoption floor.
- **XOP-003:** reject because “finite sample,” “nonlinear,” and “partially
  observed” are three underspecified directions, not one external formal
  problem. Repair would add a new model, access interface, and conclusion.

## Red-team verdict

XOP-001 survives only as a zero-credit candidate for PI consideration of one
bounded kernel **design**. It is not selected as an Idea and has no presumption
of truth, novelty, or paper viability.
