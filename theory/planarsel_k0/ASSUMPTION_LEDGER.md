# PLANARSEL-K0 assumptions-used ledger

## Theorem actually certified

For every finitely supported probability measure `P` on `R^2`, with every
listed support point assigned strictly positive mass and `V_P>0`, the proved
claim is

```math
R_3(P)\le 1/5,
```

and the frozen L1/L2 witnesses give equality.  Thus `F(2,3)=6/5`.

| Assumption or input fact | Where used | Removal / boundary status |
|---|---|---|
| finite support | source Proposition 2 is applied to the finite convex combination of squared-distance functions | Required by the frozen source object.  No countable/infinite-support extension is claimed. |
| all support masses positive | makes the listed set equal to the selectable support and avoids zero-mass dummy atoms | Zero-mass limits are handled pointwise before the limit; the theorem does not silently retain zero-mass selectable nodes. |
| Euclidean squared loss | gives the mean/variance decomposition and a PSD Gram form | Essential.  General norms or nonsquared losses are not claimed. |
| ambient dimension two | source reduction gives at most `d+1=3` support points | Essential to the global theorem.  The moment lemma itself accepts any PSD quadratic form on a three-category simplex, but that does not reduce arbitrary higher-dimensional distributions to three atoms. |
| exactly three selections | fixes denominator-three count vectors and the constants in the two moment certificates | Essential.  The general-`n` corner certificate is recorded separately but does not close all mass regimes. |
| repetition allowed | feasible empirical measures are all nonnegative count triples summing to three | Matches the source.  Without replacement is a different problem. |
| arbitrary positive real masses | used symbolically in the two mass regimes | No rationality assumption.  Rational multiset approximation is a source-equivalence check, not a proof restriction. |
| access to original support | the reduced distribution's atoms are original atoms, so every constructed count vector remains selectable from `P` | Essential.  No invented quadrature nodes or convex-hull points are used. |
| source Proposition 2 | gives same mean, no larger variance, at most three original atoms | Directly source-collided and assigned zero structural credit. |
| source exact one-dimensional theorem | dispatches collinear reduced supports | A singular-Gram limit of the moment identity also supports the check, but the source theorem is the controlling justification. |
| ordering `p_0>=p_1>=p_2` | selects one of two explicit certificate charts | Pure relabeling; ties are harmless. |
| a positive-definite edge Gram for a noncollinear triangle | expresses all geometry as `tr(GM)` | Singular PSD matrices are included by continuity/direct trace identities and correspond to collinear limits. |

## Assumptions not used

No bounded-coordinate box, general position beyond the separately treated
noncollinear case, symmetry, rational mass, attained global maximizer,
compactness of normalized supports, minimax interchange, floating-point
search result, interval solver, randomized learner, weighted selected mean,
or newly invented support point is assumed.

## Algorithmic access and claim boundary

For an explicitly listed finite weighted dataset, source sparsification is
constructive and the final selector evaluates at most four count triples.
This is a finite deterministic selection method.  The kernel does not claim
a strongly polynomial bit-complexity theorem for arbitrary real-oracle
inputs; such a claim is unnecessary for the exact information-theoretic
cell.

## Structural-credit boundary

The denominator-three categorical moment lemma is uniform over all PSD
quadratic forms and all three-category mass vectors.  It is useful beyond a
single triangle shape, but it does not handle four-category targets, all
`n`, or a higher-dimensional global support reduction.  It is therefore
preserved as a mathematical asset but is not called the reusable theorem
required by Terminal B.
