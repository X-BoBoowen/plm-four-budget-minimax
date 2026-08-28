# Expected artifacts

For a full run, expect:

- `protected_hashes.txt` with all named file and both bundle checks passing;
- two source-integrity transcripts with zero defects;
- seven unit-test transcripts ending in successful `unittest` output;
- rebuilt `candidate-build/main.pdf` and `master-build/main.pdf`, each 28 US-Letter pages;
- two build logs with no error, undefined citation/reference, or fatal style diagnostic;
- `candidate-render/` and `master-render/`, each with 28 page PNGs;
- visual checks: anonymous title/author field, substantive main text within pp. 1–9, references beginning p. 9, appendices after bibliography, no clipped formulas, missing glyphs, or blank proof pages.

Rebuilt PDF hashes need not equal the protected PDFs because deterministic scientific content can coexist with harmless generation metadata. Source-tree hashes must match exactly before and after the run.
