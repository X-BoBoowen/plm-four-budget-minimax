# Analytic figure QA

- Purpose: show the O/P ray order separation and categorical E/I/S regimes.
- Source: `paper/iclr2027_candidate_c1/figures/generate_theory_summary.py`.
- Data: deterministic formulas only; the generated CSV contains no measured or
  simulated performance observations.
- Panel A: on the O ray and mirrored P ray, inherited `AB+M=r^3`, full nuisance
  order `r^3+r^2`, ratio `1+r^{-1}`.
- Panel B: categorical regime schematic only; it does not interpolate constants
  or imply a uniform interior-to-saturation limit.
- Exports: PDF, SVG, and PNG generated from one source.
- Visual check: axis labels, legend, categorical warnings, and caption are
  readable at the final one-column page rendering; no curve encodes an unproved
  constant.
- Scientific status: explanatory analytic figure, not empirical evidence.

