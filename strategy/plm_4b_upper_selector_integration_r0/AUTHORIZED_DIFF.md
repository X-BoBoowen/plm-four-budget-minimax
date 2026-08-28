# Authorized Source Diff

## Freeze

- Frozen at: `2026-08-27T17:09:21.1409476+08:00`
- Status: `FROZEN BEFORE DERIVATIVE CREATION`

## Parent and derivative mapping

| Parent | Derivative |
|---|---|
| `paper/master_r8_r1/` | `paper/master_r9/` |
| `paper/iclr2027_candidate_c6_r1/` | `paper/iclr2027_candidate_c7/` |

## Sole scientific-source authorization

Only the following derivative files may differ scientifically from their
respective parents:

- `paper/master_r9/appendices/B_upper_proof.tex`
- `paper/iclr2027_candidate_c7/appendices/B_upper_proof.tex`

The allowed content is exactly K1 `INTEGRATION_SPEC.md` I1--I9 after applying
PI-C1--PI-C5.  Build products (`main.aux`, `main.bbl`, `main.blg`, `main.log`,
`main.out`, and `main.pdf`) may differ mechanically.  No other source, data,
figure, style, bibliography, ledger, or manuscript text may differ.

## Required source-diff verdict

For each derivative, remove the permitted build products from the comparison.
Every non-build file other than Appendix B must have the same SHA-256 as its
parent.  The two derivative Appendix B files and all other scientific sources
must be byte-identical across Master-R9 and Candidate-C7.

Any unlisted scientific difference is fatal and cannot be normalized away.

