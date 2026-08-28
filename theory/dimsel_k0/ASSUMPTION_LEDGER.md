# DIMSEL-K0 assumption ledger

| Item | Status | Where used | Audit consequence |
|---|---|---|---|
| finite support | explicit native setting | definition and source reduction | no hidden compact-support limit |
| positive variance | required only for normalized ratio | all ratio statements | singleton laws handled unnormalised |
| repetitions allowed | source-native | 20 count grid | no subset-without-replacement substitution |
| equal weights `1/3` | source-native | count means | never replaced by arbitrary convex weights |
| known support points and masses | theorem input | certificate/selector | no latent information or oracle |
| Euclidean geometry | source-native | Gram representation | all PSD Grams, including singular, are included |
| at most four atoms | inherited consequence, not assumption | Proposition 2 reduction | ratio direction independently audited |
| interior masses | temporary only | `M^{-1/2}` minimax proof | faces are deleted and handled separately |
| ordered masses | without loss by permutation | chart proof | certificate is permuted back |
| affine independence | not assumed | formulation | rank-deficient `G` explicitly included |
| unbiased count law | not assumed | CD4 | target-centred moment includes bias square |
| exact source reduction | inherited theorem | lift to arbitrary support | receives zero novelty credit |
| floating solver correctness | not assumed | falsifier only | invalid records have no theorem meaning |
| rational-grid coverage | not assumed | regression test only | continuum proof is symbolic partition |
| literature non-hit | not a novelty premise | collision audit | novelty credit remains zero |

## Boundary cases

- Four positive masses: `M` is positive definite and all 20 counts are legal.
- Three or two positive masses: delete absent categories and invoke the
  already audited lower-dimensional theorem.
- One positive mass: zero variance and zero unnormalised selection error.
- `p_i -> 0`: interior certificates remain valid along the sequence, but the
  boundary itself uses the smaller legal grid.
- Rank-deficient `G`: allowed in the scalar implication because only PSD is
  used; the exact upper moment identity is geometry-free.
- Nonattained global supremum: irrelevant to the pointwise upper proof; a
  full-dimensional rational law attains the lower value.

## No hidden scientific claims

The result assumes neither an efficient end-to-end implementation for an
implicit distribution nor publication novelty.  For explicit finite input,
the source reduction plus the chart law gives a finite selector; broader
algorithmic and paper-level claims require separate authorization.

