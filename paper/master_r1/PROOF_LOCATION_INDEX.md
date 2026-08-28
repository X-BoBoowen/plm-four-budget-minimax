# Proof Location Index

| Result or obligation | Statement locator | Complete evidence locator | Dependencies |
|---|---|---|---|
| M1 minimax characterization | Theorem 3.1, Section 3 (`thm:main`) | Appendix B (`app:main-assembly`) | lower combination; global upper |
| M1 definitions and exact quantifiers | Definition 1, Section 2 | Appendix A (`app:setup`) | measurable representation; fixed regularity tuple |
| O directional lower | Theorem 4.1, Section 4 (`thm:o-lower`) | Appendix D (`app:lower-o`) | Walsh kernel; exact mixture-distance lemma |
| P directional lower | Theorem 4.2, Section 4 (`thm:p-lower`) | Appendix E (`app:lower-p`) | independent mass table; residual-variance contraction |
| Inherited anchored lower | Section 4, equation `source-lower` | Appendix F (`app:source-lower`) | Gu et al. Appendix Theorem A.1 |
| Legal lower max-to-sum step | Section 4, equation `combined-lower` | Appendix F, equation `lower-combination-app` | same outer-supremum minimax number |
| Global M1 upper | Theorem 5.1, Section 5 (`thm:upper`) | Appendix C (`app:complete-upper`) | O/R oracle bounds; selector; fallback; expectation lift; measurability |
| Localized event and initial fits | Section 5 roadmap | Appendix C.1, Lemmas `localized-event` and `initial-fits` | all-radii complexity and joint curvature |
| O calibration and O oracle | Section 5 O program | Appendix C.1, Lemma `o-calibration` and Theorem `o-oracle` | initial fits; symbolic constants |
| R calibration, denominator, and R oracle | Section 5 R program | Appendix C.2, Lemma `r-calibration` and Theorem `r-oracle` | sample split; residual variance; symbolic constants |
| Public O/R selector | Lemma 2, Section 5 (`lem:selector`) | Lemma proof in Section 5 | declared total budgets only |
| Unsafe-cell fallback | Section 5 roadmap | Appendix C.2, Lemma `fallback` | exhaustive safe/unsafe partition |
| Tail-to-expectation | Theorem 4 roadmap | Appendices C.1--C.2 oracle tails and global assembly | clipped loss; integrated registered tail |
| Envelope equivalence | Lemma 1, Section 3 (`lem:envelope`) | Appendix G (`app:algebra`) | six regimes; `W≤4V` |
| Positive thickening and phase rays | Section 3 interpretation | Appendix H (`app:regimes`) | certified rate law; unchanged finite hard families |
| Symbolic constant DAG | Referenced in Section 5 | Appendix I (`app:constants`) | forward-only recursion |
| Borel approximate selectors | M1 convention, Section 2 | Appendix I (`app:measurability`) | countable dense representation and rational parameterizations |
| Zero-budget and small-`n` boundaries | Theorems 1--4 quantifiers | Appendices D, E, C.2, and I checklist | explicit branches/fallback; no asymptotic-only inference |

All theorem labels resolve in `main.pdf`. No Markdown assertion substitutes
for a proof required by a manuscript theorem.
