# DIMTRANS theorem-lineage map

## Native lineage

```text
Hanneke et al. 2025
  Theorem 1: exact d=1 benchmark
  Proposition 2: original-support reduction
  Proposition 20: universal benchmark/coarse upper bound
       |
       +-> COLT Question 1: fixed F(d,n)
              |
              +-> PLANARSEL exact low cells (project authority)
              +-> DIMSEL-K0 exact F(3,3)=6/5
              +-> DIMSEL-A0 exact strict cell at (4,4)
                     |
                     +-> DIMTRANS-K0 explicit strict F(n,n) lower family
                            (candidate paper theorem; global value unknown)
```

## Equal-coefficient geometry lineage

```text
Maurey / approximate Carathéodory
  -> Mirrokni et al.: ambient l_p rates
  -> Reis--Rothvoss: discrepancy/body rates
  -> Bomze et al.: exact standard-simplex grid radius
  -> Tinarrage: sharp all-simplex enclosing-radius result
```

This lineage already owns equal coefficients, repetition, type lattices and
sharp dimension-dependent covering.  DIMTRANS can only be distinct through
the distribution's own variance normalization, equivalently simultaneous
control against every support Gram.  That residual is mathematically real:
outer-radius and coordinate-norm bounds have no uniform conversion near
concentrated masses.

## Sampling/rounding lineage

```text
apportionment / unbiased type rounding
  -> dependent, swap and pipage rounding
  -> pivotal and balanced sampling
  -> unbiased matrix rounding
```

These results provide prescribed marginals, fixed cardinality, negative
correlation or discrepancy.  DIMTRANS's exact laws may be deliberately
biased; their target-centred second moment includes the bias square.  No
scalar or coordinatewise guarantee may be promoted to `S <= c M(p)` without
a separate theorem.

## Package-level nearest ancestors

| Package | Closest theorem | Collision status |
|---|---|---|
| P0 diagonal transition | Hanneke Prop.20 plus Tinarrage Thm.3/Bomze Thm.9 | Same question or grid, but neither gives the variance-normalized strict diagonal family. |
| P1 critical dimension three | Hanneke Question 1; Tinarrage dimension formula | No same-normalization low/high boundary theorem; P1 remains unproved and two-sided. |
| P2 proportional boundary | Tinarrage Thm.3; Reis--Rothvoss Thm.4 | Existing dimension regimes use ambient bodies, not `F(d,n)`; no direct collision, but explanatory novelty burden is high. |
| P3 sharp diagonal value | Bomze Thm.9 | Exact global grid optimization is known in coordinate norm; the arbitrary-Gram/mass global upper problem remains different and much harder. |

