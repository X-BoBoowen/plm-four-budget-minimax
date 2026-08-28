# Source-integrity rules

The lint scope covers all `.tex`, `.bib`, `.sty`, figure source, generated text,
and proof-ledger artifacts in Master-R3 and Candidate-C1-R1.

Required checks are:

- lone carriage returns and all illegal C0 controls;
- UTF-8 replacement characters and zero-width/invisible code points;
- suspicious literal `qquad`, `quad`, `text`, `mathrm`, `operatorname`, or
  similar tokens missing a backslash in TeX/math context;
- Unicode mathematical operators or symbols in TeX source unless explicitly
  allowed in prose comments;
- malformed/unbalanced braces and environments;
- undefined commands, references, and citations;
- duplicate labels;
- accidental word-like variables in extracted formulas;
- PDF extraction disagreement at every historically corrupted formula;
- source, log, and rendered-page consistency.

The old Candidate-C1 must fail a pre-written regression test for the known D3
defects.  The same test suite must pass on both new manuscript trees.  A test
failure or compiler failure is evidence of a defect, not a mathematical
counterexample.

Official style files copied into Candidate-C1-R1 must remain byte-identical to
the frozen official archive.  No font, margin, or spacing relaxation is legal.

