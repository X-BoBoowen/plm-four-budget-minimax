> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# Technical correctness review

Artifact reviewed: Candidate-C1 pre-revision PDF, SHA-256
`FAAA324199E14FF338E3C780A824507F5354CE9F16E3E04781B01850CBD61090`.

## Summary and correctness

The paper gives an information-theoretic expected-L1 minimax characterization
for the declared Q1/M1 bounded PLM experiment.  The statement on pages 2--3 is
properly stratified: E is nonexistence, I is the fixed-rho law, and S separates
the pairwise upper from the singleton witness for the outer lower.  I found no
quantifier exchange in equation (3) or Theorem 1.

The main-text upper argument on pages 3--4 identifies the public selector, the
two branch targets, the safe-cell fallback, the deterministic comparison to X,
and the Borel fixed-pair lift.  Appendix B supplies the operative propositions.
The paper does not treat population optimizers as learner inputs.  The lower
argument on pages 4--6 correctly uses five lower bounds on the same scalar
outer supremum, takes a maximum, and only then applies deterministic
maximum-to-sum algebra.  The factor-five and factor-two losses are explicit.
The O/P witnesses have different channels rather than a silent relabeling.

The support argument on page 7 correctly explains why saturation forces
`pi_0=0`; the paper does not obtain S by continuing an interior constant.  The
limitations on pages 8--9 are consistent with the theorem.

## Main concerns

1. The upper proof remains the most audit-intensive component.  A reader must
   verify the one-sided oracle lemmas and their measurable implementation in
   Appendix B (pages 10--11).  The main text gives enough architecture to make
   this a proof-verification burden, not a missing lemma, but complete
   independent human checking is still required.
2. The finite-mixture observation-distance calculations for P and O are
   summarized on pages 4--5 and completed in Appendices C--D (pages 11--12).
   Their exact constants and all-n caps should be checked line by line by a
   human author before submission.
3. The visible hyperlink borders on pages 3--5 and 8 are a presentation defect,
   not a mathematical defect.

## Assessment

- Correctness: 8/10; no unresolved reject-level flaw found.
- Novelty: 6/10; theorem-field contribution, not method novelty.
- Significance: 7/10 within structure-agnostic PLM theory.
- Clarity: 7/10; the proof dependency is unusually explicit.
- Assumptions: clearly disclosed; narrow but mathematically meaningful.
- Prior-work attribution: appropriate and conservative on pages 8--9.
- Appendix dependence: substantial for verification, acceptable for a theory
  paper because the main proof mechanisms and dependencies are in pages 3--7.
- ICLR relevance: strong enough for the theory track.
- Reject-level flaws: none certified; human verification remains mandatory.
- Overall score: **7/10 (accept)**.
- Confidence: **4/5**.

## Post-revision re-audit

Final Candidate-C1 PDF SHA-256:
`B380166CEF047FBF01C8ACD15F9549849A7787854C0B3463BCF997264735A177`.
The single revision hid hyperlink borders only.  Equations, labels, theorem
text, page anchors, appendices, and bibliography are unchanged.  Recompilation
and page-specific inspection preserve this review and score.
