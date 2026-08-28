# Expected-Absolute-Risk Integration Audit

## Certified analytic lemma

If a clipped loss `0<=Z<=2B0` satisfies for every `1<=z<=c n`

`P{Z>K[R+alpha sqrt(z/n)+z/n]} <= C exp(-z)+p0`,

with uniformly bounded `alpha`, then layer-cake integration and the changes
of variables `u=K alpha sqrt(z/n)` and `u=Kz/n` give

`E Z <= C'(R+n^-1/2+p0+exp(-c n))`.

For `z<1`, the threshold at `z=1` covers the interval.  For `z>cn`, clipping
and the endpoint probability cover the remainder.  The argument also holds
at `n=1` after enlarging the fixed constant.  A fixed-confidence statement
does not satisfy the premise.

This proves the integration calculation and U22.  It does not prove U21:
the O and R audits did not construct a complete tail family satisfying the
premise.  Therefore no expected-risk upper receives certification.

