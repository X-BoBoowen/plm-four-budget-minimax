# ALS-HADAMARD-K1-R1 independent exact-validation results

## Protocol and independence

The correction validation protocol was frozen before new tests, source, or
certificate results. The implementation imports no original K1 source and
uses only Python exact integers and `fractions.Fraction`. It rebuilds the
Walsh factors and CP differential from their mathematical definitions.

## Test-first evidence

The six-test suite was written before the independent module existed and
failed with the expected

`ModuleNotFoundError: ... correction.src.independent_exact`.

After the minimal Hessian/normal-equation implementation was added, all
`6/6` tests passed. The RED and GREEN transcripts are stored separately.

## Exact route

For `b=4,L=4`, the direct CP differential `A` was scaled to the integer sparse
operator `B=8A`. The exact diagonal Hessian blocks were verified as

- `B_P^T B_P=64 I_512`;
- `B_Q^T B_Q=16 I_512`;
- `B_R^T B_R=16 I_512`.

The complete ordered sweep was generated from the three implicit block normal
equations. No finite difference or floating eigensolver was used.

## Exact certificate

| Field | Result |
|---|---:|
| Walsh values | `{-1/2,+1/2}` |
| parameter dimension | `1536` |
| Hessian diagonal residual | `0` |
| Hessian symmetry residual | `0` |
| standard basis vectors checked | `1536` |
| `J^2-J` residual | `0` |
| exact trace | `256` |
| explicit tangent basis | `256` vectors, all fixed |
| explicit complement basis | `1280` vectors, all killed |
| direct-sum dimension | `1536` |
| rank / nullity | `256 / 1280` |
| range / kernel | `T_*M / N` |
| minimal polynomial | `x(x-1)` |
| extra Jordan chain | `false` |

The tangent basis uses unique in-block `Q/R` pivots and compensating `P`
changes. The complementary basis uses every raw `P` coordinate and every
off-block or missing-row `Q/R` coordinate. Their pivots are disjoint, so the
rank/nullity claim is a strict exact direct-sum certificate rather than a
numerical rank estimate.

## Hostile vectors

- Cross-block `Q` and `R` basis directions are killed exactly.
- The joint first-order missing-row perturbation across all three modes is
  killed exactly.
- All `512` old-`P` basis directions are killed, explicitly auditing the
  frozen `P->Q->R` order.
- In-block `Q/R` directions survive only with their unique compensating `P`
  changes, matching the fixed-graph tangent.

## Evidence boundary

The certificate supports the base-point linear algebra. It does not certify a
forward-invariant neighborhood, all-trajectory Gram control, nonlinear
quotient contraction, a rate/radius, an attraction probability, or random-
model transfer. No experimental evidence was generated.
