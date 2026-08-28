# PMOE-C0 Quantifier and Boundary Audit

## Central quantifiers

- **Source assumption:** `exists T'<T, forall t>=T', exists class witnesses,
  forall population inputs`.
- **Not present:** fixed witness experts, distinct witnesses, a strict margin,
  a high-probability statement for the assumption, or a lower bound on
  `T-T'`.
- **Theorem probability:** generic `w.h.p.` is defined in the appendix, but
  the theorem statement does not partition randomness among the i.i.d.
  sample, Gaussian initializations, and minibatch ordering.
- **Main defect:** the allowed case `T'=T-1` is incompatible with the
  polynomial post-entry descent count used in F.5.

## Boundary table

| Boundary | Source legality | Audit consequence |
|---|---|---|
| `n=1` | illegal for pMoE because Section 3.1 requires positive `l<n` | R4's “trivial” boundary is not source-native |
| `l=1` | legal when `n>1` | strongest hard-selection/starvation regime; ties remain unspecified |
| `l=n` | outside the pMoE condition `l<n`; used only to identify a CNN special case | cannot validate Theorem 4.5 |
| `k=1` | model algebra admits a single expert, but the sparse-mixture interpretation degenerates | no meaningful expert specialization claim |
| `k=2` | legal | minimal nontrivial expert symmetry remains |
| minimal width | theorem requires its polynomial lower bound | small-width dynamics cannot certify the theorem regime |
| `d=1` | impossible with unit `o_1,o_2` and `<o_1,o_2> in (-1,1)` | illegal data model |
| `B=1` | generally violates the theorem's polynomial batch lower bound | not a theorem-valid boundary except vacuous parameter coincidences |
| full batch `B=N` | forces `T=1` under `T=N/B` | leaves essentially no legal `T'<T` learning window and is not the intended theorem regime |
| separation -> 0 | `|delta_d|` or `|delta_r| -> 1` sends `delta` to infinity | sample/width/iteration requirements diverge |
| exact score tie | possible on routing hyperplanes | update is underspecified because no tie rule is given |
| near tie | legal | no strict margin protects persistence |
| exact zero Gaussian output | probability zero | cannot support a positive-measure counterclaim |
| weak/adverse output alignment | positive probability | source has no lower-tail exclusion in the routing assumption |
| finite `T=N/B` | mandatory | exposes the missing lower bound on `T-T'` |
| population balls | mandatory | requires uniform routing beyond the finite training set |

## Step-size and dependence

Theorem 4.5 specifies one small learning rate for simultaneous router and
expert updates. It does not supply a separate time-scale separation. Appendix
H conditions couple permissible movement, width, activation stability, batch
concentration, and the number of steps. These dependencies cannot be replaced
by a first-step or population-gradient calculation without theorem drift.

## Verdict

The source quantifiers are neither the frozen R4-C02 quantifiers nor sufficient
for the claimed verbatim end-to-end implication. Several frequently proposed
minimal cases (`n=1`, `l=n`, `d=1`, generic `B=1`) are not legal theorem
instances.

