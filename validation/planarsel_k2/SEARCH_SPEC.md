# PLANARSEL-K2 frozen search and certificate specification

Protocol dependency: `strategy/planarsel_k2/KERNEL_PROTOCOL.md`, SHA-256
`1EE8E22C85065C5DB38E1481AF00082D0696FB731FDE15D523DFBD2BA92A5307`.

Status: `PRE-IMPLEMENTATION SPECIFICATION`; search output cannot prove a
continuous theorem.

## 1. Exact certificate schemas

### Rare-face positive certificate

Record `n,p,c,mu,x,a,theta`, the two legal count vectors, exact weights,
centered moment, target matrix, slack, both slack diagonals, off-diagonal and
determinant.  Passage requires exact rational equality with the PI-supplied
formulas and PSD slack.

### CD positive certificate

Record a finite map from legal counts in `Gamma_n` to nonnegative rational
weights.  The independent verifier checks mass normalization, count legality,
weight normalization, every centered-moment entry and all `2x2` principal
minors of `cM(p)-S`.

### Counterexample certificate

Record rational `p`, rational symmetric `G`, exact PSD principal minors,
`tr(GM)>0`, all `binom(n+2,2)` quadratic values, their minimum, the target and
strict positive separation.  No partial active-set check can pass.

## 2. n=4 exact-atlas search

The ordered core is the closed triangle in edge coordinates `(p1,p2)` with
vertices

```text
(1/8,1/8), (7/16,1/8), (1/3,1/3).
```

Candidate generation may enumerate all four-count subsets and solve the four
equality equations at rational masses.  Promotion to an atlas additionally
requires symbolic coefficient functions, their exact sign regions, exact PSD
slack, a proof that the union covers the entire triangle, boundary
compatibility and permutation images.  Counts or bases observed on a grid are
discovery evidence only.

## 3. Extended falsifier frame

Budgets: every integer `n=4,...,20`.

For each budget, include rational masses from:

1. exact `p2=1/(2n)` and symmetric/core boundary families;
2. both sides of `p1+p2=(2n-1)/n^2` when order constraints allow;
3. integer crossings of `np_i` and `2np_i` with rational perturbations;
4. ordered symmetric and near-symmetric core points;
5. deterministic seeded interior rational points;
6. points where the exploratory active basis changes.

At each mass, the floating finite-geometry minimax optimizer may nominate a
geometry.  Every nominee with slack above `-10^-8`, and every apparent strict
violation, must be rationalized and passed through the exact counterexample
schema.  The output retains worst mass, `G`, all active counts, normalized
value, target, slack, eigenvalue and residual.

## 4. Evidence separation

- `EXACT_RATIONAL`: fractions and exhaustive finite checks.
- `EXACT_SYMBOLIC`: displayed algebra with independently checked identities.
- `CERTIFIED_INTERVAL`: outward-rounded interval domain certificate; none is
  assumed available.
- `HEURISTIC_FLOAT`: candidate generation and basis discovery only.

The driver must label every record.  Solver infeasibility, timeout and search
non-hit have no mathematical disposition.

