# DIMTRANS-K0 frozen mathematical family

**Freeze time:** `2026-08-13T14:41:33.6305509+08:00`

For every integer `n>=4`, freeze:

\[
d=n,\qquad m=n+1,\qquad
p_n(a)=(\underbrace{a,\ldots,a}_{n\text{ entries}},b),
\quad b=1-na,\quad 0<a<1/n.
\]

Legal repeated equal-weight selections are integer counts

\[
k\in\mathbb N^{n+1},\qquad \mathbf1^Tk=n,
\qquad q=k/n,
\]

and

\[
M(p)=\operatorname{diag}(p)-pp^T.
\]

The frozen light-contrast and light-versus-heavy subspaces are

\[
A=\{x:x_{n+1}=0,\ \sum_{i=1}^nx_i=0\},
\]

\[
z=(1,\ldots,1,-n),\qquad
P_B={zz^T\over n(n+1)},
\]

with `P_A` the Euclidean orthogonal projection onto `A`.  The only admissible
dual family is

\[
G=uP_A+vP_B,\qquad u,v\ge0,
\qquad \operatorname{tr}(GM(p))=1.
\]

The only permitted count summaries are

\[
s=\sum_{i=1}^nk_i,\qquad h=\sum_{i=1}^nk_i^2.
\]

The inherited exact base case that every candidate must recover is

```text
n=4
a=3/25, b=13/25
u=175/76, v=125/228
c=263/1824
active s-orbits: 1 and 2
primal orbit totals: 322/475 and 153/475
single-count weights: 161/950 on each of four s=1 counts,
                      51/950 on each of six s=2 counts.
```

Neither the mass family, Gram family, normalization, base case nor orbit
selection priority may be changed after observations.

