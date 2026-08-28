# SR-1 Explicit Open-Problem Ledger

## XOP-001 — LeJEPA output/latent dimension mismatch

- **Primary source/locus:** SRC-001, Section 7, “What if the dimension is
  wrong?”, especially arXiv HTML lines 312--314.
- **Source statement:** “Understanding this interaction is an important open
  problem with direct consequences for JEPA design.”
- **Faithful problem:** In the paper's population LeJEPA objective and Gaussian
  world, determine the global-optimum representation behavior when encoder
  dimension `m` differs from latent dimension `n`: source-specified subspace
  selection versus superposition for `m<n`, and collapse versus redundancy for
  `m>n`.
- **Access/assumptions retained:** positive pairs from the stationary Gaussian
  additive-noise world; unknown observation map; measurable encoder; alignment
  objective; exact standard-Gaussian output constraint, now in the stated
  `m`-dimensional output; population/global-optimum setting.
- **Status:** passed E1--E10 and all three audits.
- **Portfolio label:** `EXTERNALLY SOURCED PROBLEM — ELIGIBLE FOR PI CONSIDERATION OF ONE BOUNDED KERNEL DESIGN`.
- **Credit:** zero; neither truth, novelty, tractability, Idea, Program, nor
  paper status is claimed.

## XOP-002 — non-Gaussian first-harmonic LeJEPA identifiability

- **Primary source/locus:** SRC-001, Appendix F, “Beyond Gaussian latents,”
  especially arXiv HTML lines 895--898.
- **Source statement:** “A rigorous treatment of this non-Gaussian
  generalization is an interesting direction”.
- **Faithful problem:** Under the source's i.i.d. identical arbitrary latent
  distributions and common transition structure, rigorously treat its stated
  simultaneous first-harmonic representation and the resulting orthogonal-plus-
  shared-monotone identifiability.
- **Status:** first fatal failure `E6 — standard mathematics or routine
  extension`; closed.
- **Reason:** the source itself supplies the Sturm--Liouville eigenspace route,
  spectral ordering, target equivalence, and connection to established SFA.
  What remains is presented as rigorous treatment rather than a missing
  mechanism. The scan may not inflate that formalization task into a program.

## XOP-003 — controlled-world-model extensions

- **Primary source/locus:** SRC-002, Conclusion, arXiv HTML lines 253--256.
- **Source statement:** “Future work should extend these guarantees to
  finite-sample settings and to nonlinear or partially observed dynamics.”
- **Faithful problem attempt:** extend the paper's population theorem beyond
  invertible observations, linear Gaussian latent dynamics, and exact
  representation constraints.
- **Status:** first fatal failure `E2 — no faithful exact formalization`;
  `UNDER-SPECIFIED EXTERNAL PROBLEM — NOT ADOPTABLE`.
- **Reason:** the source does not select a nonlinear dynamics class, partial-
  observation model, finite-sample learner/class, error target, or quantifier
  structure. Choosing any of these would add substantive content.

## Non-record leads

- SRC-001's finite-sample/training-dynamics limitation was located after two S2
  records had consumed the frozen stratum cap. It was not assigned an ID or
  used to replace a failed record.
- SRC-003's broad “underdeveloped” premise is answered by SRC-003's own
  end-to-end theorem framework; it never became a preliminary record.
- SRC-004's apparent open optimization question was answered in the same full
  text and never became a preliminary record.
