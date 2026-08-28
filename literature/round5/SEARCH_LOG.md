# Phase 1R5A Search Log

## Frozen boundary and tooling

- R4 lessons/protocol frozen: `2026-08-09T17:40:51.4392223+08:00`.
- No query below preceded that freeze.
- The integrated web-search endpoint returned empty payloads for exact anchor
  queries and direct arXiv opens.  This was recorded as a tool failure, never as
  a source non-hit.
- Fallback discovery used read-only arXiv Atom, arXiv/ar5iv full HTML, DBLP,
  Crossref and official proceedings URLs.  Full-text loci, not snippets,
  support the decisions.

## Query families

| Object | Synonym/formulation query family 1 | Query family 2 | Backward/current/adjacent checks | Outcome |
|---|---|---|---|---|
| `R5-O01` | `influence leave-one-out exact ridge regression`; `case deletion influence leverage residual` | `static influence exact retraining ranking`; `PRESS Sherman Morrison data attribution` | Allen 1974; Koh--Liang 2017; Ren 2025; Lee 2025/26; Deng 2026 | exact deletion factor is classical; the residual ranking question is a finite sign check, not a new theorem object |
| `R5-O02` | `stagewise data attribution order dependence`; `sample order influence linear SGD` | `trajectory data attribution exact recurrence`; `accumulative SGD leave-one-out influence` | Lee; Shi 2025; Deng 2026; local R2-G03 commutator history | native finite recurrence exists, but its proposed order boundary reopens the old affine update/commutator object |
| `R5-O03` | `top-p truncated support probability margin`; `nucleus support perturbation stability` | `approximate probability oracle support recovery`; `threshold margin weighted automaton` | Bhattamishra; Weiss; Ye; robust sorting/polyhedral feasibility | no exact paper-level collision located; with known states it reduces to ordinary finite ordering/cumulative-threshold feasibility, while hidden states add a forbidden representation bridge |
| `R5-O04` | `next symbol prediction regular language positive examples`; `NSP labels DFA PAC learning` | `PDFA learning membership equivalence conditional probabilities`; `weighted automata queries counterexamples` | Bhattamishra Theorem 3.4/Cor. 3.4.1; Angluin; Kearns--Valiant; Weiss; Daviaud--Johnson | positive-example hardness and query-rich learning cells are already occupied |
| `R5-O05` | `truncated backprop bilevel descent direction`; `finite-step hypergradient alignment` | `iterative differentiation hypergradient bias quadratic`; `Neumann truncation condition number` | Shaban 2019; Grazzi 2020; Giovannelli 2021; Ji--Liang 2023; Ji 2025/26 | a fixed quadratic instance is decided by one matrix inner-product sign; general guarantees/counterexamples are already neighboring the exact object |
| `R5-O06` | `lower-level uniform convexity implicit differentiation`; `degenerate Hessian hypergradient` | `general convex bilevel small hypergradient hardness`; `uniform convex differentiability necessary sufficient` | Chen--Xu--Zhang 2024; Wu et al. Theorem 4.1 and Lemma B.6; Ji 2025/26 | exact necessary/sufficient differentiability condition is directly published |

## Current-forward checks

- **Attribution:** arXiv results through 2026-08 included Deng et al.
  arXiv:2605.18814, step-resolved/trajectory attribution papers, and directional
  influence.  None rescues `R5-O01`; Deng and Shi further occupy `R5-O02`'s
  generic recurrence/error story.
- **Automata:** the 2025 NSP hardness paper is itself the decisive current
  result.  2025 weighted-automata work (Daviaud--Johnson journal version) makes
  the effectiveness/completeness distinction explicit.  No current exact
  top-`p` result was promoted from a non-hit.
- **Bilevel:** Wu et al. 2026 and Ji's ICML 2026 lower bound were checked, as
  were 2026 single-loop analyses.  They reinforce the dense neighborhood but
  do not create an unoccupied finite sign/condition-number object.

## Source-status checks

- ArXiv Atom verified identifiers, versions, author order and dates for every
  arXiv source used.
- Crossref verified Allen, Angluin and Kearns--Valiant DOI metadata.
- DBLP verified the public CoRR records and the NeurIPS/PMLR/LMCS publication
  records used in the ledger.
- The PI-supplied ICLR 2026 venue tags could not be independently read from
  OpenReview because automated access was challenged; the primary manuscripts
  remained fully available, so this is not a decisive evidence gap.

## Search-credit rule

No source non-hit is treated as novelty, truth or eligibility evidence.  The
Round-5 decisions rest on direct theorem occupation, historical reopening or a
demonstrated reduction to standard finite mathematics.
