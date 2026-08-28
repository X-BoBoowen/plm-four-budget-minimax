# DIMTRANS-K0 field-level collision matrix

| Field | DIMTRANS-K0 | Governing/open problem | Tinarrage/Bomze | Discrepancy/quantization | Apportionment/sampling | Quadrature |
|---|---|---|---|---|---|---|
| input | arbitrary finite population encoded by rational `p` and support Gram | same | simplex/convex-set vertices | convex body or probability vector | quotas/inclusion probabilities | random evaluated pool and target mean |
| output access | exactly `n` original points, repetition, equal `1/n` weights | same | repeated grid barycenter | often equal weight, but ambient norm | random integer allocation | generally optimized nonuniform positive weights |
| normalization | full-population variance `tr(GM(p))` | same | enclosing ball or coordinate norm | ambient body/norm | marginal variance or quota | RKHS worst-case error |
| dimension/sample | `d=n`, every integer `n>=4` | open cells | all `d,k`, different target | asymptotic/general | allocation size | pool size and truncation dimension |
| conclusion | explicit strict lower family and exact selected-mass SDP value | benchmark and question | sharp covering radius | order bounds | marginal guarantees | positive-weight upper bounds |
| central mechanism | competition of `A` and `B` covariance modes | absent | regular-simplex/type-lattice geometry | vector balancing/type rounding | unbiased/dependent rounding | random convex hull |

## Direct-collision test

A direct collision would need all of: original-support access, repeated equal
weights, the exact mean-loss ratio, target covariance normalization, integer
quantifier `n>=4`, and a theorem implying the displayed `a_n,c_n` family (or
a stronger same-interface result).  None of the eleven inspected primary
results meets those fields simultaneously.

## Non-credit boundary

The denominator grid, repeated barycenters, group symmetrization, pivotal
sampling, dependent rounding, approximate Caratheodory and positive
quadrature are known ingredients.  DIMTRANS-K0 receives no novelty or paper
credit from recombining their vocabulary.  Only an independent later audit
may assess priority.
