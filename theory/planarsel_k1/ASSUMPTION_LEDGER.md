# PLANARSEL-K1 assumption ledger

| Assumption / convention | Used where | Status and consequence |
|---|---|---|
| Finite support in `R^2`, positive listed masses | original `R_n` object | Frozen source interface; zero-mass categories are deleted rather than made selectable. |
| Repetition allowed; exactly `n` unweighted selections | every theorem | Frozen.  No without-replacement substitution is made in the final selector; hypergeometric sampling is only a proof distribution over repeated count vectors. |
| Nonzero total variance | normalized ratio | Required.  A one-point distribution has zero unnormalized error and is outside the ratio. |
| Support reduction to at most three original atoms | categorical reduction | Source Proposition 2; correct for arbitrary real masses, but zero new credit. |
| Edge-coordinate mass covariance `M(p)` | minimax and CD | Positive definite only for three positive masses.  Proper faces are reduced before duality. |
| Geometry matrix `G>=0` | categorical planar embedding | Includes rank-one/collinear geometries; no positive-definiteness assumption is used in the scalar inequality. |
| Interior `p` in the displayed two-dimensional minimax | compactness proof | Necessary because singular `M` makes the unreduced normalized `G`-set unbounded.  Boundary faces have their own lower-dimensional theorem. |
| Rational `p,G` | exact computation only | Not a theorem restriction.  Floating searches are not extended to irrational masses without symbolic cell coverage. |
| `2np_i` integral | half-population structural theorem | Explicit arithmetic regime, not silently generalized.  Enables an actual population of `2n` categorical balls. |
| Unbiasedness `E q=p` | half-population lemma and bias-obstruction lemma only | Not assumed by (CD) or the original deterministic selector.  It is proved impossible below the sharp coordinate threshold. |
| At most four active count vectors | proof compression | Follows from Caratheodory in the affine hull of `Sym_2`; it is an existence statement, not a polynomial-time basis-identification theorem over all real inputs. |
| Primary-source cutoff `2026-08-12T23:59:59+08:00` | collision audit | Frozen.  Search misses have no novelty value. |

## Boundary and risk checks

- `p_i -> 0`: active-face reduction is exact at zero; for positive rare masses
  the unbiased obstruction shows a discontinuous strategy change is necessary.
- `np_i` crossing an integer: hypergeometric integrality cells do not give a
  continuous proof; the failed atlas audit records this gap.
- Equal/tied masses: the half-population theorem is permutation symmetric;
  the falsifier includes the balanced point.
- Rank-one/extremely anisotropic `G`: covered by the primal SDP and explicitly
  attained in the `n=5,6` falsifier outputs.
- Bias: every moment is centered at the target `p`; covariance and centered
  second moment are never identified unless `E q=p` is proved.
- Loewner versus coordinate bounds: the exact certificates check the two
  diagonal slacks and determinant.  Coordinate variance alone is never used
  as PSD domination.
- Parity: half-population sampling exists for every `n`; balanced
  `p=(1/3,1/3,1/3)` additionally requires `3|2n`.  No global parity theorem is
  inferred.
- Fixed-`n` atlas: rational basis feasibility is not continuous coverage and
  is not promoted.

## No hidden strengthening

K1 assumes no weighted selected mean, invented support point, bounded support
radius, known optimal selector, randomized output requirement, favorable
triangle, positive-definite geometry, rational input, or oracle beyond finite
support access.  The only restricted theorem is labeled by its exact
`p in Gamma_{2n}` arithmetic premise.
