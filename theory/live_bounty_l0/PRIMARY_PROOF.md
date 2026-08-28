# Primary proof — product-threshold knockout

Evidence: `EXACT PROOF` except where the existing threshold learner is invoked as
a cited black box.

## Theorem

Let `k,N>=1` and let `C_{k,N}` be as in `DEFINITIONS.md`. Fix
`alpha,beta in (0,1)`, `epsilon>0`, and `delta in (0,1)`. Define

`epsilon_0=epsilon/2`,

`delta_0=delta/(1+exp(epsilon/2))`,

and

`m_0=m_thr(N;alpha/2,beta/(2k),epsilon_0,delta_0)`.

If

`n >= (2k/alpha) max{2m_0,8 ln(2k/beta)}`,

then `C_{k,N}` has a substitution-`(epsilon,delta)`-DP realizable PAC learner
with error at most `alpha` and failure probability at most `beta`. Moreover,
`|C_{k,N}|=(N+1)^k` and `VC(C_{k,N})=k`.

## Proof

### Step 1 — cardinality

Every vector `t in {0,...,N}^k` defines one concept. If `t != t'`, choose a
block `j` with `t_j != t'_j`; the two threshold functions differ at an ordered
point lying between the two thresholds. Hence the parametrization is injective
and `|C_{k,N}|=(N+1)^k`.

### Step 2 — VC lower bound

Choose one point `x_j` in each block. Given arbitrary bits
`b_1,...,b_k`, choose `t_j<=x_j` when `b_j=1` and `t_j>x_j` when `b_j=0`.
Thus all `2^k` traces occur and `VC(C_{k,N})>=k`.

### Step 3 — VC upper bound

If a set contains two points `(j,x)<(j,x')` from one block, every threshold is
monotone on that block. Therefore the labeling `(1,0)` on those two points is
impossible. Such a set is not shattered. A shattered set contains at most one
point from each of `k` blocks, so `VC(C_{k,N})<=k`. Steps 2–3 give equality.

### Step 4 — learner

For a labeled sample `S`, let `S_j` be the subsequence whose public block index
is `j`. If `|S_j|>=m_0`, run the threshold learner with parameters
`(alpha/2,beta/(2k),epsilon_0,delta_0)`; otherwise output a fixed threshold on
that block. Return the product of the `k` block hypotheses.

### Step 5 — privacy

Under insertion/deletion adjacency, one record changes exactly one `S_j`.
Parallel composition therefore makes the full vector
`(epsilon_0,delta_0)`-DP under that adjacency. A substitution is a deletion
followed by an insertion. The two-step group-privacy inequality is

`Pr[A(S) in E] <= exp(2 epsilon_0) Pr[A(S') in E]
                   +(1+exp(epsilon_0)) delta_0`.

By the definitions of `epsilon_0` and `delta_0`, this is precisely bounded by
`exp(epsilon) Pr[A(S') in E]+delta`. Hence the learner is substitution-
`(epsilon,delta)`-DP. This argument permits an improper base learner; when the
base threshold learner is proper, the product output is proper.

### Step 6 — accuracy on light blocks

Let `q_j=P[J=j]` and call block `j` light when
`q_j<alpha/(2k)`. Even an arbitrary hypothesis incurs at most `q_j` global
error on block `j`, so all light blocks together contribute less than
`k alpha/(2k)=alpha/2`.

### Step 7 — enough samples on heavy blocks

For a heavy block, `q_j>=alpha/(2k)`. Let `M_j=|S_j|`, so
`M_j~Binomial(n,q_j)` and

`mu_j=n q_j >= max{2m_0,8 ln(2k/beta)}`.

Since `m_0<=mu_j/2`, the multiplicative Chernoff inequality gives

`Pr[M_j<m_0] <= Pr[M_j<mu_j/2] <= exp(-mu_j/8)
              <= beta/(2k)`.

A union bound over at most `k` heavy blocks makes the sample-count failure at
most `beta/2`.

### Step 8 — conditional learning and global error

Conditioned on the block counts, records inside each block are i.i.d. from the
conditional distribution and are realizable by its threshold. The base learner
fails on any heavy block with probability at most `beta/(2k)`; another union
bound gives failure at most `beta/2`. On the complementary event every heavy
block has conditional error at most `alpha/2`, so its total contribution is at
most

`sum_{heavy j} q_j (alpha/2) <= alpha/2`.

Adding the light-block contribution gives total error at most `alpha`, and the
two failure events total at most `beta`. This completes the proof.

## Asymptotic consequence

The known approximate-private threshold learner makes `m_0` iterated-
logarithmic in `N` up to standard parameter/polylogarithmic factors. For
`N=2^(2^k)`, `log|C_{k,N}|=Theta(k2^k)`, while the theorem's upper bound is
polynomial in `k` (up to iterated and ordinary logarithms) at the frozen
constant accuracy/privacy/confidence regime and negligible `delta`. Therefore
this family cannot have sample complexity `Omega(log|C_{k,N}|)`.

