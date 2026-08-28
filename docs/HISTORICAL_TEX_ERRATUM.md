# Historical TeX erratum: bare carriage return in `\rm`

Two byte-identical historical Appendix B sources preserve a bare carriage-return byte at zero-based byte offset `2518`:

- [`paper/iclr2027_candidate_c1/appendices/B_upper_proof.tex`](../paper/iclr2027_candidate_c1/appendices/B_upper_proof.tex)
- [`paper/master_r2/appendices/B_upper_proof.tex`](../paper/master_r2/appendices/B_upper_proof.tex)

At that location, the bytes read `{<CR>m Borel}` in a token intended to be `{\rm Borel}`. These files belong to the historical Candidate-C1/Master-R2 generation and are not controlling artifacts. Their exact bytes are retained for provenance and have not been rewritten.

The corrected successor lineage is Candidate-C1-R1/Master-R3: [`paper/iclr2027_candidate_c1_r1/appendices/B_upper_proof.tex`](../paper/iclr2027_candidate_c1_r1/appendices/B_upper_proof.tex) and [`paper/master_r3/appendices/B_upper_proof.tex`](../paper/master_r3/appendices/B_upper_proof.tex) contain the later complete Appendix B without that control byte. The public verifier rejects unexpected text control bytes and permits only the two historical paths above at the exact documented offset, followed by byte `m`.
