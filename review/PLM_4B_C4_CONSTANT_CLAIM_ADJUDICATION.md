> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# Candidate-C4 constant-claim adjudication

Issue: S-01 alleges that Theorem 1(I) states \(C_\rho<1\).

## Direct evidence

1. Candidate-C4 PDF SHA-256
   F78A14D9377388B893DC7033F0308BCC62BF46F8150710E3F0DBFDB2CFA05226,
   page 3, Theorem 1(I), visibly prints
   \[
   0<c_\rho\le C_\rho<\infty.
   \]
2. Master-R6 main.tex line 148 contains the exact source
   “there are \(0<c_\rho\le C_\rho<\infty\)”.
3. Master-R6 PDF SHA-256
   D6C5CE86678D1E71F6BBCD2C8443EC98E3CE6BD80011206BA8668763BE5F1798
   was built from the same controlling theorem source.
4. Literal source-history search finds the same \(<\infty\) field in
   Candidate-C1, Candidate-C1-R1, Candidate-C2, Candidate-C3, Candidate-C4,
   and Master-R2 through Master-R6.  No checked authoritative source version
   contains \(C_\rho<1\).

## Failure mechanism in the review

Text extraction of Candidate-C4 page 3 renders the infinity glyph as the
digit “1”.  A 180-dpi visual rendering resolves the glyph unambiguously as
\(\infty\).  Thus the review's copied text is an OCR/text-extraction error,
not a PDF/TeX disagreement.

## Disposition

- Independent verification: false.
- Severity after adjudication: none.
- Theorem impact: none.
- Manuscript action: NO ACTION; retain
  \(0<c_\rho\le C_\rho<\infty\).
- Build-integrity escalation: not triggered because TeX and visual PDF agree.
- Reviewer evidence status: S-01 is retained as AI red-team provenance but is
  not promoted into a scientific defect.

Final classification: FALSE POSITIVE / NO ACTION.
