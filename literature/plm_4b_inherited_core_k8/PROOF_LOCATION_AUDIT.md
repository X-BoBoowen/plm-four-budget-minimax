# Theorem A.1 Proof-Location and Supplement Audit

## Public-path exhaustion

1. Official arXiv page: v1 only; links PDF, HTML, and TeX source, but no
   separate supplement.
2. PDF: contains Theorem A.1 and the statement that all proofs are in the
   supplemental materials; no proof section follows Theorem A.1.
3. Experimental HTML: reproduces Appendix A.1 and stops after the theorem
   before Appendix B; no proof.
4. TeX archive: complete inventory recorded in `SOURCE_ARCHIVE_MANIFEST.md`.
   `main.tex` lines 76--81 contain a commented supplement block and a
   commented `\input{supp.tex}`. The archive has no `supp.tex`.
5. Exact-title/identifier supplement queries: returned the arXiv work and
   mirrors of the same paper, not a proof-bearing supplement.
6. Author research page: for this manuscript, it exposes only one arXiv
   link; no supplement, conference page, code, or proof link.

## Direct answer

The supplement meant by “All the proofs are collected in the supplemental
materials” is **not publicly available in the audited source bundle or any
explicitly linked author record as of the audit time**.

This is not inferred from a search non-hit alone. It is certified by the
official archive inventory, the commented missing file inclusion, the PDF and
HTML termination points, and the author page's single-link record.

## Consequence

Theorem A.1 has a public statement but no public proof, raw laws, divergence
calculation, testing construction, exact hard public pair, variance-by-label
certificate, M1 representation, or all-n closure. The generic sentence
“L-infinity balls ... and sparse linear models” cannot fill those fields.

The absence is not an external access outage: all official records were
successfully retrieved. Therefore Terminal F is inapplicable. The correct
evidentiary classification is citation-only unless another frozen source slot
can be activated by an actual proof citation. No such citation is public.

