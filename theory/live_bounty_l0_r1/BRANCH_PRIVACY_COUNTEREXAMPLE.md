# Branch-boundary privacy counterexample

Evidence level: `EXACT PROOF` of a logical counterexample to the original
privacy implication. This file does not claim that the concrete threshold
learner necessarily violates differential privacy.

## Composite mechanism under audit

Fix an integer `m_0>=1`, a fixed hypothesis `h_fix`, and a randomized base
mechanism `Q`. Define

`M(S)=h_fix` if `|S|<m_0`,

and

`M(S)=Q(S)` if `|S|>=m_0`.

The historical proof argued that if `Q` is add/remove-DP, then partitioning the
global sample by public block changes only one block and hence `M` may be used
inside a parallel-composition argument. The following counterexample disproves
that implication.

## Explicit add/remove neighbors

Let

`S_-=(z_1,...,z_{m_0-1})`

be any block dataset of size `m_0-1`, and let

`S_+=S_- union {z_*}`

be the dataset obtained by inserting one record. Thus `S_-` and `S_+` are
add/remove adjacent and straddle the branch boundary.

For `m_0=1`, `S_-` is the empty dataset and `S_+={z_*}`. No assumption on the
records or labels is needed.

## A randomized base mechanism that is itself 0-DP

Choose a second output hypothesis `h_alt != h_fix`. Define `Q` on every input
dataset, of every size, independently of the data:

- output `h_alt` with probability `1/2`;
- output `h_fix` with probability `1/2`.

For every pair of datasets `D,D'` and every output event `E`, the laws `Q(D)`
and `Q(D')` are identical. Hence `Q` is `(0,0)`-DP under substitution,
add/remove, and any other adjacency relation.

## Exact violating event

Let

`E={h_alt}`.

At the two neighboring datasets,

`Pr[M(S_-) in E]=0`,

because the below-threshold branch deterministically outputs `h_fix`, whereas

`Pr[M(S_+) in E]=1/2`,

because the at-threshold branch invokes `Q`.

If `M` were `(epsilon,delta)`-DP for add/remove adjacency, the ordered pair
`(S_+,S_-)` would require

`1/2 <= exp(epsilon) * 0 + delta = delta`.

This is false for every finite `epsilon` and every `delta<1/2`. In particular,
it is false in the frozen negligible-`delta` regime. The reverse ordered
inequality is harmless, but DP requires both ordered neighboring comparisons.

More generally, if a data-independent base mechanism assigns probability `q`
to an event disjoint from `h_fix`, the branch composite fails
`(epsilon,delta)`-DP for every `delta<q`, regardless of `epsilon`.

## Exact logical conclusion

Proved:

1. “`Q` is DP” plus “one add/remove change affects only one block” does **not**
   imply that the threshold-branched composite `M` is DP.
2. The missing obligation is a neighboring-length comparison between the fixed
   output law below `m_0` and the base-learner law at `m_0`.
3. Parallel composition cannot repair a component mechanism that already fails
   its own adjacency inequality.

Not proved:

1. the particular approximate-private threshold learner used in L0 violates
   add/remove DP;
2. every possible choice of `h_fix` and concrete base learner violates DP;
3. an always-run all-length mechanism cannot repair the theorem.

Those claims depend on the concrete algorithm's output laws, adjacency proof,
and definition at all sample lengths and are audited separately.

## Boundary `m_0=0`

When `m_0=0`, the condition `|S|<m_0` is never true, so the branch mechanism
reduces to `Q` on all inputs. The counterexample does not apply. This does not
save the historical theorem, whose nontrivial learning threshold has
`m_0>=1`, but it is required for complete quantifier accounting.
