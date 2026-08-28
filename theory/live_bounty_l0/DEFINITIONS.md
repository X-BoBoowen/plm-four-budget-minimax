# Definitions for the bounded LIVE-BOUNTY-L0 probe

## Selection state

LB1 is status-ineligible, so no LB1 mathematical object is instantiated. LB2 is
live and receives only the frozen bounded lower-fork probe. No deep theorem target
has yet been selected in this file.

## Private PAC learning

For a finite class `C subset {0,1}^X`, a randomized learner `A` is an
`(alpha,beta)` realizable PAC learner if, for every distribution `P` on `X` and
every `c in C`, on `n` i.i.d. examples `(x,c(x))`, it outputs `h` satisfying

`P[h(x) != c(x)] <= alpha`

with probability at least `1-beta`. Improper output is allowed.

The learner is `(epsilon,delta)`-DP under substitution adjacency when, for all
samples of the same size differing in one record and measurable output events
`E`,

`Pr[A(S) in E] <= exp(epsilon) Pr[A(S') in E] + delta`.

Insertion/deletion adjacency is used as an intermediate device below. Two
insertion/deletion changes imply substitution privacy
`(2 epsilon_0,(1+exp(epsilon_0)) delta_0)` by group privacy.

## Finite threshold product

For integers `k,N >= 1`, set

`X_{k,N} = [k] x {0,...,N-1}`.

For `t=(t_1,...,t_k) in {0,...,N}^k`, define

`c_t(j,x) = 1{x >= t_j}`.

The product-threshold class is

`C_{k,N}={c_t:t in {0,...,N}^k}`.

This is a direct product of `k` finite threshold classes on disjoint, publicly
identified blocks. It is selected as a falsifier of the tempting idea that a
large-cardinality product of individually hard thresholds automatically yields
the source's `Omega(log|C|)` approximate-private lower bound.

## Threshold learner black box

Let

`m_thr(N;eta,gamma,epsilon_0,delta_0)`

be a sample size sufficient for a realizable threshold learner on `N` ordered
points that is `(epsilon_0,delta_0)`-DP under insertion/deletion and has
conditional error at most `eta` with failure probability at most `gamma`.
Current threshold/VC-one results make this iterated-logarithmic in `N` up to the
standard privacy, accuracy, confidence, and polylogarithmic factors.

## Evidence labels

- Definition and combinatorial proofs: `EXACT PROOF`.
- Exhaustive small-case enumeration: `CERTIFIED FINITE`.
- No status-search or finite-search non-hit is used as mathematical evidence.

