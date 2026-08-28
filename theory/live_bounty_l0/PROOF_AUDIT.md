# Proof audit

## Product-threshold theorem

| Obligation | Independent check | Verdict |
|---|---|---|
| parameter-to-concept injectivity | distinguish unequal thresholds inside a differing block | pass |
| VC lower | explicit threshold choice realizes every one-point-per-block labeling | pass |
| VC upper | forbidden monotone trace `(1,0)` for two ordered same-block points | pass |
| privacy notion | insertion/deletion parallel composition followed by exact two-change group-privacy constants | pass |
| conditional i.i.d. law | binomial thinning of i.i.d. examples | pass |
| heavy-block count | multiplicative Chernoff with `m_0<=mu/2` and `mu>=8 ln(2k/beta)` | pass |
| confidence | two union bounds, each at most `beta/2` | pass |
| total error | light mass `<alpha/2`; heavy weighted error `<=alpha/2` | pass |
| asymptotic separation from `log|C|` | `N=2^(2^k)` gives `log|C|=Theta(k2^k)` | pass |

## Finite independent sanity check

`CERTIFIED FINITE`: exhaustive enumeration verified cardinality and VC for every
`1<=k<=3` and `1<=N<=4`, including the forbidden same-block trace and all
one-point-per-block traces. Four tests pass. The enumeration is not used in the
general proof.

## Edge and quantifier audit

- Minimum `k=N=1` behaves as stated.
- Equality in the heavy threshold causes no strict-inequality gap.
- `delta` is not enlarged or silently set to zero.
- Improper output is allowed; the upper is valid even if the base learner is
  improper.
- No runtime statement is inferred.
- No lower bound is inferred from an online theorem.

## Fatal limitations

The proof certifies only that one natural family is easy. It does not rule out
the existence requested by LB2 and does not identify the combinatorial quantity
that characterizes private sample complexity. A positive program would still
need both a hard family and an approximate-private lower-bound mechanism.

## Audit verdict

The bounded knockout proof passes on its stated scope. It does not pass the
source-recognizable theorem or single-remaining-bridge gates.

