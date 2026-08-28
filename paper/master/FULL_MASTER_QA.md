# Full Technical Master QA

QA time: `2026-08-14`. Terminal evaluation is scientific and production
based; page count is not a target.

## Source and structure

- The master is the single source of truth; no `paper/iclr2027/` directory
  exists.
- Main narrative: eight ordered section files. Proof integration: Appendices
  A--I, with the complete upper proof split internally into C1/C2 only.
- Drafting order followed the frozen evidence-first sequence: setup, main
  law, O/P mechanisms, upper, proofs, related work, discussion, conclusion,
  introduction, title, abstract.
- `references.bib` is byte-identical to the verified project bibliography.
- Figure 1 has deterministic Python source and PDF/SVG/PNG outputs; it plots
  the analytic function `min(z,1)` and contains no simulated evidence.
- CPU synthetic experiment: `NOT NEEDED`; none was run.

## Scientific audits

- Claim--evidence: all primary claims map to a theorem/proof or an explicit
  attributed dependency in `MANUSCRIPT_CLAIM_LEDGER.md`.
- Proof completeness: main assembly, M1 selectors, symbolic constants, O/R
  upper routes, fallback, expectation lift, O/P lower routes, P variance
  legality, anchored source lower, max-to-sum, `V`/`W` algebra, thickening,
  and boundary branches all occur in the PDF.
- Attribution: the native experiment and `q+AB+M` lower are ceded to Gu et
  al.; the O/R upper architecture is ceded to TAME; fuzzy and anchored lower
  ancestry is explicit.
- Limitations: known budgets, no adaptation, M1, PLM-specific expected-L1
  target, no arbitrary uncoded classes, no runtime/practical claim, and no
  general-functional extension are stated in the main text.
- Forbidden proof shortcuts scan: zero uses of `clearly`, `obviously`,
  `straightforward`, `by symmetry`, `standard argument`, or `routine` in
  manuscript TeX.
- Overclaim scan: no priority/`first` claim and no `novel estimator` claim.

## Compilation and visual QA

- Engine: Tectonic 0.17.0 with the official Tectonic bundle.
- Result: successful BibTeX and PDF build; 19 letter-size, unencrypted pages.
- Log: zero LaTeX errors, undefined control sequences, undefined citations,
  undefined references, multiply defined labels, or overfull boxes.
- Remaining messages: benign underfull boxes in the dense prior-work table
  and one Appendix A paragraph; no clipping or margin violation was observed.
- Visual audit: every page rendered and inspected; first page exposes the
  matching law and capacity-saturation mechanism, the analytic figure is
  readable, tables remain within the text block, and complete appendices
  follow the references in the same PDF.
- Anonymous draft: no author identity and no final-copy switch.
- AI-use and theoretical reproducibility statements are included.

## Template boundary

The official ICLR 2027 guide was checked, but its advertised 2027 archive
returned 404 at the audit time and the official template repository exposed
only archives through 2026. The manuscript therefore uses the latest
attainable official 2026 style as a temporary basis with an explicit ICLR
2027 anonymous header. This is disclosed, not represented as retrieval of an
unavailable archive. Replacement and layout re-audit are mandatory before a
future conference cut.

## Frozen artifact hashes

- `main.pdf`:
  `BF3ED854E1E8A72399E2B2EFCE9DF585A1300174C530E23E79752A5F0C0575AE`
- `main.tex`:
  `4BF2A72EEC6DC775C4CF9E912D9998A6EB69141906327804E078A50A64F1E714`
- analytic figure PDF:
  `AA8BB7FD17D7EA23DE654B4052853D04F9CD87D697888A101AA40D015BC146E0`
- figure source:
  `E6F298C9008FC05963753838CD1A92E31EAF78A22A9AC2FBE8BBFE7951FC6111`

QA verdict: no unresolved proof gap or unsupported primary manuscript claim
was identified. Distillation, official-2027-template replacement, and a
fresh literature audit remain separately authorizable future work.
