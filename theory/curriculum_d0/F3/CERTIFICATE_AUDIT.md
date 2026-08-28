# F3 certificate audit

| Claim | Evidence | Audit boundary |
|---|---|---|
| diagonal invariance | EXACT PROOF | equality preserved sample by sample |
| diagonal codimension | EXACT PROOF | `(m-1)(d+2)` |
| continuous-law probability | EXACT PROOF | zero for absolutely continuous laws only |
| transverse block | EXACT PROOF | exact directional derivative for `z>0`; identity for `z<0` |
| width repetition | EXACT PROOF | `m-1` standard-representation copies |
| AB transverse contraction | EXACT PROOF | exact cubic + Sturm count: 3 roots in `(-1,1)` |
| BA transverse expansion | EXACT PROOF | exact cubic; root in `(2,3)` |
| approximate eigenvalues | HEURISTIC | `AB rho≈0.997909`, `BA rho≈2.688187`; not used for certification |
| nonlinear near-diagonal tube | NON-HIT — ZERO EVIDENCE | not inferred from linearization |
| width/probability boundary | absent | independent counting would fail S4 |

The exact matrices and polynomials are computed with `Fraction`; Sturm root
counts use exact polynomial division.  Floating-point eigenvalues are reported
only as diagnostics.  No grid non-hit is treated as proof.

