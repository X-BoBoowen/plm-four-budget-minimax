# Bounded perturbation diagnostics

These are post-derivation floating checks, not basin evidence. The instance is
`b=4,L=4`; four preregistered perturbation types were run for six sweeps at
`epsilon=10^-3` and `10^-2`.

| epsilon | case | initial relative loss | fixed residual after sweep 0 | fixed residual after sweep 1 | fixed residual after sweep 2 | minimum observed Gram eigenvalue |
|---:|---|---:|---:|---:|---:|---:|
| `1e-3` | missing triple | `0.7071068473895162` | `1.731e-3` | `1.000e-6` | `1.11e-16` | `0.2499995` |
| `1e-3` | cross-block triple | `0.7071068474779046` | `1.732e-3` | `5.000e-7` | `1.54e-15` | `0.2499995` |
| `1e-3` | seeded ambient | `0.7071068036918110` | `9.436e-4` | `1.455e-8` | `2.42e-15` | `0.2499138` |
| `1e-3` | finite scaling gauge | `0.7071067811865476` | `3.04e-16` | `7.04e-16` | `9.17e-16` | `0.2500000` |
| `1e-2` | missing triple | `0.7071133228884268` | `1.726e-2` | `1.001e-4` | `6.41e-15` | `0.2499500` |
| `1e-2` | cross-block triple | `0.7071134112759512` | `1.732e-2` | `5.000e-5` | `1.18e-15` | `0.2499500` |
| `1e-2` | seeded ambient | `0.7071090315821396` | `9.436e-3` | `1.455e-6` | `2.21e-15` | `0.2491399` |
| `1e-2` | finite scaling gauge | `0.7071067811865476` | `3.51e-16` | `0` | `0` | `0.2500000` |

The three nongauge cases return numerically to the positive-loss fixed set in
two sweeps and the finite scaling case is fixed to roundoff. This is consistent
with the zero normal derivative but does not certify a forward-invariant
neighborhood, a universal contraction rate, or a basin.
