# DIMSEL-INVEST-A0 theorem-lineage map

## 1. Native lineage

```text
Hanneke et al. 2025 native repeated-support selection
  -> exact d=1 benchmark and support reduction (Theorem 1, Proposition 2)
  -> COLT fixed-dimensional open problem
  -> PLANARSEL exact F(2,3), F(2,4) assets
  -> DIMSEL-K0 exact F(3,3)=6/5
  -> A0 exact d=n=4 refutation of 1/(2n-1)
       -> T1/T2 false
       -> possible T3 boundary program, not yet authorized
```

## 2. Equal-coefficient convex-geometry lineage

```text
Maurey empirical method
  -> Barman / Mirrokni et al.: dimension-free ambient-norm sparsification
  -> Reis--Rothvoss: discrepancy/body bounds
  -> Bomze et al.: exact standard-simplex grid covering
  -> Tinarrage: sharp all-simplex outer-radius theorem
```

These results share equal coefficients and often repetition, so they are not
merely keyword neighbors.  The remaining field difference is essential:
DIMSEL divides the squared support-geometry error by that same distribution's
variance, equivalently asks for a guarantee against every Gram matrix through
`S<=cM(p)`.  Outer radius or coordinate `l2` error cannot be uniformly
converted to this denominator near simplex faces.

## 3. Sampling/rounding lineage

```text
unbiased apportionment / dependent rounding
  -> prescribed marginals + cardinality + negative correlation
  -> pivotal/cube/balanced sampling variance control
  -> probability-type quantization and matrix rounding
```

The frozen CD laws may be biased relative to `p`, and that bias is part of the
target-centred second moment.  Marginal preservation is therefore neither a
free strengthening nor the missing theorem.  The A0 rooted cap makes the
difference concrete: enforcing the special first-moment inequality can destroy
a split route even where a direct CD certificate exists.

## 4. Target-level collision map

| Target | Closest theorem | Same input/access? | Same normalization? | Same quantifiers/conclusion? | Direct implication? |
|---|---|---:|---:|---:|---:|
| T1 | Tinarrage Theorem 3 | Mostly | No | No | No; T1 is independently false. |
| T2 | Bomze Theorem 9 / Tinarrage Theorem 3 | Probability grid yes; support geometry only in Tinarrage | No | No | No; T2 is independently false. |
| T3 | Tinarrage's dimension-dependent sharp radius | Mostly | No | No `F(d,n)` boundary | No; dangerous explanatory ancestor. |
| T4 | Chauvet--Ruiz-Gazen Theorem 1; cube/dependent rounding | Different marginal model | No | No split iff-condition | No. |

## 5. Current lineage verdict

No inspected theorem directly states the A0 exact rational obstruction or a
sharp variance-normalized dimension transition.  Because forward-citation
coverage was rate-limited and T3 has not yet been formulated as a program,
the strongest defensible label is:

`CONDITIONALLY DISTINCT FROM INSPECTED THEOREMS — NOT NOVELTY-CLEARED`.

