# DIMSEL-INVEST-A0 independent integrity replication

**Verdict:** `PASS`.  This audit did not import any DIMSEL-K0 proof or
validation function.  It preserves the accepted theorem `F(3,3)=6/5`.

## 1. Authority and source theorem

The four required authorities independently rehashed to their PI-accepted
values:

| Artifact | SHA-256 |
|---|---|
| `strategy/dimsel_k0/FINAL_DECISION.md` | `0F537527A40C828F2A955A85DE3115EEE62649CC0E0823C72D65208B04063E08` |
| `theory/dimsel_k0/FOUR_CATEGORY_CERTIFICATE.md` | `208CA4DC38CDA92420D1C75A3ADACE24EBA10AE8B567DE869C6C2BD245E03727` |
| `theory/dimsel_k0/LOWER_CONSTRUCTIONS.md` | `07198EDCFA449526568285E4520A67965DB3B5959D67FFFEA05B1E08537D6E9C` |
| `validation/dimsel_k0/RESULT.md` | `3537157B7BBA437244CFC93D765816BBC354F3F8F97F14B72D811EF9996BD1BC` |

The governing 32-page primary PDF was reread independently.  Proposition 2
quantifies over a closed convex parameter set and strictly convex losses
`f_1,...,f_N`; every convex combination `g` has another convex combination
`g'` using at most `d+1` of the original functions, with the same minimizer and
`min g' <= min g`.  In the squared-loss specialization this means:

1. the reduced law is supported on original support points;
2. its mean is exactly the original mean;
3. its variance is no larger than the original variance;
4. the appendix first treats finite supported distributions, exactly the
   native finite-data interface;
5. selected points remain original support points with repetition; and
6. restricting the selector to the reduced support can only increase the
   selected-mean numerator, while the denominator weakly decreases, so the
   reduced ratio is at least the original ratio.  The lower-bound direction is
   therefore the one used by DIMSEL-K0.

## 2. Continuum chart audit

Let `p_0>=p_1>=p_2>=p_3>0` and `sum p_i=1`.

- **Dominant:** `p_0>=4/9`.
- **Balanced:** if dominant fails but `p_2>=1/6`.
- **Split:** otherwise, so `p_0<4/9` and `p_2<1/6`.

These three predicates are exhaustive and disjoint under the stated priority.
Substitution of the independently transcribed weights gives weight sum one and
the target-centred second moment `M(p)/5` in every chart.  It is not a
covariance calculation: the bias term is retained in
`E[(Q-p)(Q-p)^T]`.

The nonnegativity checks reduce to the chart predicates and ordering.  The
most dangerous balanced coefficient is

\[
 (6p_0+3p_2-2)/5.
\]

Because ordering implies `p_0>=1/4` and the chart has `p_2>=1/6`, its
numerator is at least `6/4+3/6-2=0`.  In the split chart,
`p_1>2/9>1/6` and `p_0>1/3`, which make its two non-obvious weights
nonnegative.  On a proper face the absent category is deleted before the
lower-dimensional theorem is invoked; no count using an absent category is
retained.

An independent denominator-220 rational sweep checked 74,953 ordered
positive masses: 50,478 dominant, 4,739 split and 19,736 balanced.  Every
weight was nonnegative, every weight sum was one and all nine matrix residuals
were exactly zero.  This finite sweep is a regression check; the inequalities
above are the continuum proof.

## 3. Full-dimensional lower witness

The independently transcribed mass and Gram matrix are

\[
p=(31/50,3/20,13/100,1/10),\qquad
G=\begin{pmatrix}
93/25&1/5&9/25\\
1/5&69/22&17/20\\
9/25&17/20&987/400
\end{pmatrix}.
\]

The leading principal minors are
`93/25`, `1279/110`, `226323/8800`, all positive.  The population variance is
`17783/17600`; the minimum count loss is `17783/88000`, hence the ratio is
exactly `1/5`.  The independently enumerated 20 losses, in lexicographic count
order, are:

```text
(0,0,0,3) 162543/88000      (0,0,1,2) 893527/792000
(0,0,2,1) 1011247/792000    (0,0,3,0) 201783/88000
(0,1,0,2) 240349/264000     (0,1,1,1) 136069/264000
(0,1,2,0) 782447/792000     (0,2,0,1) 313829/264000
(0,2,1,0) 885167/792000     (0,3,0,0) 236023/88000
(1,0,0,2) 198109/264000     (1,0,1,1) 309647/792000
(1,0,2,0) 237349/264000     (1,1,0,1) 24823/88000
(1,1,1,0) 195247/792000     (1,2,0,0) 271589/264000
(2,0,0,1) 17783/88000      (2,0,1,0) 17783/88000
(2,1,0,0) 17783/88000      (3,0,0,0) 17783/88000
```

## 4. Independent implementation status

`validation/dimsel_invest_a0/independent_replay.py` shares no implementation
with DIMSEL-K0.  Its five preregistered tests pass: count enumeration, three
known chart points, balanced boundary, all 20 asymmetric losses/ratio, and
positive principal minors.  No integrity fatal gate fired.

