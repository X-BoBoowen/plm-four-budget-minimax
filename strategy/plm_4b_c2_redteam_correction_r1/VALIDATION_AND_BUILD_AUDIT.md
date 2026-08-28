# R1 validation, build, and visual audit

Audit time: `2026-08-24T21:47:04.6551821+08:00`.

## Exact and mutation suites

| Suite | Result | Role |
|---|---:|---|
| CRAD membership K0 | 9/9 PASS | positive `c_rad`, scaled membership, budgets and exact variance |
| scalar-q K1 | 9/9 PASS | target cap, all-n splice, exact likelihood/testing boundary |
| upper empirical K2 | 11/11 PASS | joint curvature, O/R all-z source map and absorption |
| correction-integration R0 mutations | 16/16 PASS | preserves C01--C12 and rejects legacy defects |
| C2-R1 mutations | 12/12 PASS | rejects missing envelope, spike admission, old conditional premise, incomplete shells, internal language, missing TAME/rebuild map |

Registered predecessor/correction suites: `57/57 PASS`.  The R0 and R1
production validators independently return `PASS issues=none` on both
Master-R5 and Candidate-C3.

Additional exact hard-family replays:

| Family | Result | Covered fields |
|---|---:|---|
| P | 7/7 PASS | legal/boundary membership, exact Gram/reference and distance corruption |
| O | 9/9 PASS | legal strict interior, variance, cancellation, Gram/reference and distance |
| ab | 16/16 PASS | raw law, membership, variance, target, public-information and mixture |
| M | 19/19 PASS | six atoms, dual budgets, variance, target, Gram/reference and mixture |

The q replay is K1.  These numerical/exact suites are falsifiers and
regression evidence; analytic certificates in Appendices C--G carry the proof.

## Proof accounting

The recursive matrix has 90 distinct rows: `CLOSED-A=89`, `CLOSED-B=1`,
`OPEN=0`, `KILLED=0`.  The sole type-B leaf remains the field-mapped BBM
Theorem 2.1 transfer.  No new external proof dependency was introduced.

## Master-R5 build and visual audit

- Tectonic `0.17.0`; neutral registered Fontconfig.
- PDF SHA-256:
  `1AF33CDF00B2A6605C0AF339A923B18E2D3799848345E785915A63DB23025FEB`.
- 33 pages, US Letter, unencrypted.
- substantive main text ends page 9; page 10 begins reproducibility/disclosure
  and references before Appendix A.
- log counts: 0 LaTeX error, undefined control, undefined citation/reference,
  duplicate/multiply-defined label, overfull/underfull box, LaTeX warning, or
  package warning.
- every page rendered at 144 dpi; contact sheet inspected; pages 1, 3, 9--10,
  12--16, and 33 inspected at full resolution.
- no clipping, overlap, blank page, broken formula, or unreadable figure.
- final neutral-Fontconfig render is pixel-identical on 33/33 pages to the
  first successful master render.

## Candidate-C3 build and equivalence audit

- Candidate did not exist at the Master-R5 source freeze.
- its 30 registered scientific files have the identical ordered aggregate
  `1CA218553224EFF261B2779843BBEC9BC01063C9FAA29F6F0677F61CB71E967C`.
- PDF SHA-256:
  `342315A80B4B6CB9701CC6A58DEF728E407A84673F426CD6FB0D0311D2E162A1`.
- 33 pages, US Letter, same zero-defect log counts and page boundary.
- Candidate and Master renders are pixel-identical on 33/33 pages.
- metadata is generic (`LaTeX with hyperref`, `xdvipdfmx`, creation time);
  extracted text contains no identity, account, hostname, local path, or
  internal-review phrase.

## Reproducibility and protection

The relative figure command succeeds with the available Python 3.11
scientific environment and rebuilds the analytic outputs.  An initial attempt
with the bundled dependency interpreter failed because matplotlib was absent;
that environment failure was not treated as mathematical evidence.

All 34 rows in the frozen R0 protected-input manifest rehash exactly, with
zero file-count, byte-count, or aggregate mismatch.  Candidate-C2, Master-R4,
the three raw red-team ZIPs, canonical bibliography, K0--K2 assets, and both
closed H2 reference archives remain unmodified.  The reference archives were
not listed, extracted, or used; only their outer ZIP file hashes were checked.

Verdict: `ALL R1 VALIDATION, BUILD, VISUAL, EQUIVALENCE, AND PROTECTION GATES PASS`.
