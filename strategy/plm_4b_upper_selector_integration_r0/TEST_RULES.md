# Frozen Test Rules

- Frozen at: `2026-08-27T17:09:21.1409476+08:00`
- Tests precede derivative manuscript edits.

## Required red-green behavior

The new source validator must reject the unmodified Candidate-C6-R1 for the
known missing repair and accept only a derivative satisfying PI-C1--PI-C5.
Each registered mutation must be applied to a temporary copy, must make the
validator fail for the intended reason, and must leave project artifacts
unchanged.

## Required mutations

1. comparator slack enters the selector;
2. frozen `K_d`, `K_\lambda`, or `\vartheta_\rho` is redefined downstream;
3. a population norm is used where the objective requires an empirical norm;
4. an infinite comparator-event intersection/common-event claim appears;
5. zero treatment-vector branch is absent or incomplete;
6. raw and clipped outputs are interchanged without projection
   nonexpansiveness;
7. PI-C1 malformed `0,qquad` text appears;
8. PI-C2 ambiguous or numerically incorrect risk constant appears.

## Full verification

- exact source-tree diff and Master/Candidate byte identity;
- Appendix B symbol-binding and constant-DAG checks;
- B.12--B.30, fallback, Q1, empirical-norm proof checklist;
- existing exact/symbolic PLM regressions relevant to the upper theorem;
- two clean LaTeX builds and clean logs;
- nine-page main-text boundary and official template;
- PDF metadata anonymity and pagewise raster equivalence;
- complete protected-file rehash.

Tests are evidence but do not replace the proof audit.

