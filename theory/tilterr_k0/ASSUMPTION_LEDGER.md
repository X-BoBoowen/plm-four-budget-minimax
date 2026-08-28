# Assumption and measure ledger

| ID | Assumption / object | Used for | Status |
|---|---|---|---|
| A1 | `p` Borel, `supp(p) subset B_2(C)` | finite clean tilt and moment bound | Frozen / source-native |
| A2 | `sigma in (0,1)` | positive smooth noised density | Frozen |
| A3 | Gaussian VP marginal `tX+sigma G` | completed-square identity | Frozen |
| A4 | linear reward `<v,x>` only | all results | Frozen |
| A5 | measurable `e_sigma` | general operator theorem | Frozen |
| A6 | base `L2(p_sigma)` | no-go | Explicit measure |
| A7 | base `L^{2r}(p_sigma)`, `r>1` | Holder/Renyi upper | Added norm case explicitly requested |
| A8 | pointwise all-space error | `L-infinity` transfer | Stronger error model, audit only |
| A9 | `p=delta_0,d=1,v>0` | registered falsifier | Legal special case |
| A10 | `C_c^infinity` bump and gradient primitive | smooth/gradient strengthening | Constructed, not assumed globally |
| A11 | target-forward `L2(q_{v,sigma})` | robust sampler theorem | Source theorem premise, not base premise |
| A12 | Chen et al. grid/smoothness or early stopping/projection | S1 consequence | Source assumptions; no frozen substitution |

## Explicitly unavailable

No target samples, target-score oracle, pointwise exact learned score,
quadratic reward, classifier-free guidance, conditional model, alternative
heuristic, or Route-S2 dynamics is assumed.

## Measure audit

- Training/base norm: `p_sigma`.
- Shifted target norm: `tilde p_{sigma,v}` with `dtilde p=L dp_sigma`.
- Algorithm target norm: `q_{v,sigma}`; translation `Y=X+a v` identifies it
  with the preceding shifted measure.
- Robust sampler norm: target forward marginal at every theorem grid time.
- A pointwise-in-`sigma` bound does not by itself imply an integrated-time
  bound unless its weighted supremum/integral is finite.

## Endpoint audit

At `sigma=0`, a separate clean-support bound can be finite; at every
`sigma>0`, the base-`L2` operator norm is infinite for `v!=0`.  As
`sigma->1`, the finite-`r` Renyi factor diverges.  Neither endpoint belongs to
the frozen open interval as an attained point.

