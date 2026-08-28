# Frozen No-Scientific-Drift Rules

**Frozen:** `2026-08-23T13:28:07.2017173+08:00`, before candidate creation.

## Required equality

- Every file under `sections/` and `appendices/` must be byte-identical to Master-R1.
- `references.bib`, Figure 1 data/source, and all table content must be byte-identical.
- All 14 theorem-like environments, nine proof environments, and 97 displayed-math environments must match exactly.
- Title, abstract, contribution hierarchy, known-budget boundary, M1 restriction, non-polynomial-time limitation, and TAME attribution must remain present and unchanged.

## Permitted `main.tex` difference

Only a standard hyperlink-appearance setting that hides visible frames while preserving annotations is allowed, plus path/build lines strictly required by the copied candidate directory. The official style and BST may not change.

## Fatal gate

Any other content difference is scientific drift and triggers `SCIENTIFIC OR LITERATURE BLOCKER — RETURN TO PI`. It may not be excused as formatting, polishing, compression, or a minor edit.
