# K2 — The regime `m > n` under local Lipschitz regularity

Certificate status: `PROVED CONDITIONAL OBSTRUCTION`

Credit status: `CLASSICAL DIMENSION OBSTRUCTION — ZERO PAPER CREDIT`

## Proposition K2

Let `m>n`. There is no locally Lipschitz map `h:R^n->R^m` satisfying `h#gamma_n=gamma_m`.

In particular, a finite feed-forward network built from locally Lipschitz layers and activations cannot satisfy the exact Gaussian pushforward constraint when its output dimension exceeds its input dimension.

## Proof certificate

1. Assume for contradiction that `h` is locally Lipschitz and `h#gamma_n=gamma_m`.
2. For each positive integer `R`, let `B_R={x:||x||<=R}`.
3. Local Lipschitzness gives, for every point of the compact set `B_R`, a neighborhood on which `h` has a finite Lipschitz constant.
4. A finite subcover of `B_R`, followed by subdivision of each line segment into pieces lying in members of that cover, gives a finite constant `L_R` for which `h|_{B_R}` is `L_R`-Lipschitz.
5. A Lipschitz map does not increase Hausdorff dimension. Hence `dim_H h(B_R)<=n`.
6. Since `m>n`, the `m`-dimensional Lebesgue measure of `h(B_R)` is zero.
7. Because `R^n` is the countable union of the balls `B_R`,
   `h(R^n)=union_{R>=1}h(B_R)`
   also has `m`-dimensional Lebesgue measure zero.
8. The Gaussian measure `gamma_m` has a density with respect to `m`-dimensional Lebesgue measure. Therefore `gamma_m(h(R^n))=0`.
9. On the other hand, `h#gamma_n` is supported on `h(R^n)`, so `(h#gamma_n)(h(R^n))=1`.
10. Steps 8 and 9 contradict `h#gamma_n=gamma_m`.

## Neural-network consequence

Affine maps are globally Lipschitz. ReLU, leaky ReLU, sigmoid, tanh, softplus, and the usual smooth coordinatewise activations are locally Lipschitz. Finite compositions of locally Lipschitz maps are locally Lipschitz. K2 therefore excludes exact feasibility for finite networks made from these components when `m>n`. It does not exclude approximation in a distributional metric.

## Continuity is not local Lipschitzness

The proof uses the dimension control in steps 4–6. That control fails for general continuous maps: continuous measure-preserving space-filling maps from an interval onto a higher-dimensional cube exist. Thus the statement “no continuous feasible map for `m>n`” does not follow from K2, and this audit does not assert it.

Mapping a measure-preserving space-filling construction through distribution functions gives exact measure-theoretic feasibility on full-measure sets, but endpoint behavior must be checked before claiming a globally continuous Gaussian-to-Gaussian representative. No such continuity claim is needed here.

## Boundary audit

- `m=n`: the obstruction disappears; orthogonal linear maps from K1 are feasible.
- `n=1,m=2`: the same proof applies, while K3 supplies a measurable non-Lipschitz feasible map.
- Local Lipschitzness is imposed only in this conditional claim. It is not inserted into the frozen measurable source model.
- A solver failure, discretization failure, or network training failure would not prove K2. The certificate above is geometric and exact.

## Independent cross-check

Cover `B_R` by at most `c_{n,R} delta^{-n}` cubes of side `delta`. An `L_R`-Lipschitz image of each cube lies in an `m`-ball of radius at most `c_n L_R delta`. The total `m`-dimensional outer volume of this cover is at most

`c_{n,m,R} L_R^m delta^{m-n}`.

Because `m-n>0`, letting `delta` decrease to zero gives zero `m`-dimensional volume for `h(B_R)`. Exhaustion by balls produces the same contradiction with the positive Gaussian density without invoking differentiability.

## Attempted counterexample

A Peano- or Hilbert-type space-filling map evades the dimension conclusion only by failing local Lipschitz regularity. It therefore confirms the sharp location of this proof obligation rather than refuting K2.
