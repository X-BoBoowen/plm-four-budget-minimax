# Build and page audit

Engine: Tectonic 0.17.0 with the frozen ICLR 2027 local style bundle and the registered font configuration.

| Artifact | Pages | Paper size | Encrypted | Compile diagnostics |
|---|---:|---|---|---|
| Candidate-C1-R1 | 28 | US Letter | no | 0 errors, undefined citations/references, overfull boxes, underfull boxes, or package/LaTeX warnings |
| Master-R3 | 28 | US Letter | no | same |

The two final rendered page sets are pixel-identical.  The PDFs may differ in harmless generation metadata and therefore need not have identical file hashes.

ICLR page audit: substantive main text occupies pages 1--9.  References begin on page 9 and continue on page 10.  Appendix A begins on page 10 after the bibliography; the proof supplement ends on page 28.  The official style files are byte-identical to the protected Candidate-C1-R0 copies.

Extracted-text audit found no replacement character, literal qquad repair token, filesystem path, author identity, or undefined-reference marker.  Required reproducibility and AI-use statements remain on page 9.

Verdict: build, anonymity, page-limit, and page-integrity gates pass.
