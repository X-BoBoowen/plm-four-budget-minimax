# General categorical covariance-domination formulation

All unqualified theorem statements in this file are
`CANDIDATE / UNPROVED / NOT NOVELTY-CLEARED`.

## 1. Native finite problem

For `m=d+1` categories, denominator `n`, mass vector `p in Delta_m`, and

\[
\mathcal Q_{m,n}=\{k/n:k\in\mathbb N^m,\ \mathbf1^Tk=n\},
\]

let a selector certificate be a probability law `alpha` on
`Q_{m,n}`.  Its target-centred moment is

\[
S_\alpha(p)=\sum_{q\in\mathcal Q_{m,n}}
 \alpha_q(q-p)(q-p)^T,
\qquad M(p)=\operatorname{diag}(p)-pp^T.
\]

The frozen low-dimensional target asks whether

\[
\forall p\in\Delta_m\quad\exists\alpha:\quad
S_\alpha(p)\preceq c_nM(p),\qquad c_n=(2n-1)^{-1}. \tag{CD}
\]

This is a finite SDP for fixed `p,m,n`, but the all-`p` statement is a
continuum theorem.  Equality is not required.  A certificate yields an
equal-weight repeated-support selector for every support geometry by taking
the trace after congruence with its Gram matrix.

## 2. Frozen canonical split

Split parent category `r` in proportions `(1-theta,theta)`.  Given parent
count `K_r`, independently send each of its occurrences to the new child with
probability `theta`.  If `L` is the deterministic mass-splitting map and `v`
is the new within-parent contrast, the law of total second moment gives

\[
S_{\rm child}=LS_{\rm parent}L^T+
 {\mathbb E Q_r\over n}\theta(1-\theta)vv^T,
\]

where `Q_r=K_r/n`, while

\[
M_{\rm child}=LM_{\rm parent}L^T+
p_r\theta(1-\theta)vv^T.
\]

Thus a sufficient rooted marginal condition is

\[
\mathbb E Q_r\le nc_np_r. \tag{Root}
\]

For a three-leaf block, a second canonical split inherits the same inequality
because its expected child frequency is its mass fraction times
`E Q_r`.  Therefore one rooted condition would suffice for both splits.

## 3. Exact necessary cap for the frozen route

The scalar `r,r` entry of (CD) and Jensen's inequality imply

\[
(p_r-\mathbb E Q_r)^2\le c_np_r(1-p_r).
\]

Combining this with (Root), when `nc_n<1`, gives the exact necessary condition

\[
p_r\le {c_n\over c_n+(1-nc_n)^2}. \tag{Cap}
\]

At `n=4,c_4=1/7`, (Cap) is `p_r<=7/16`.  For the uniform five-category
mass, every frozen aggregation chooses a three-leaf block of mass `3/5`.
Consequently all ten rooted aggregations are exactly infeasible.  This kills
the frozen canonical-splitting induction route without saying that the direct
five-category SDP is infeasible.

Indeed, at the uniform five-mass the law that omits one category uniformly
and takes one copy of each remaining category has
`S=M/16`, strictly better than `M/7`.  Direct feasibility and rooted-split
feasibility are therefore genuinely different notions.

