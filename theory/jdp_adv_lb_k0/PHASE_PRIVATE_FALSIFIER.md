# JDP-ADV-LB-K0 Phase-Private Falsifier

Status: `EXACT FAMILY FALSIFIER — PUBLISHED PRIVATE-OPE THEOREM + EXACT REDUCTION`

## 1. Why the naive one-release route is not the certificate

A single prefix explore/release/exploit plan cannot invoke the whole-half Gram
identity. For `b>=2`, an adversarial permutation can place all rows satisfying
`s_1=s_2` before all rows satisfying `s_1=-s_2`. The first set lies in a
codimension-one subspace and reveals no `e_1-e_2` contrast, while the next set
uses that contrast. Thus “balanced at the end” does not certify a uniformly
conditioned prefix. Search failure is not used; this explicit prefix shows why
that particular proof template stops.

The successful falsifier instead uses data-independent sparse exploration and
a private low-switching experts algorithm. It remains phase-private and needs
no favorable row order or prefix covariance.

## 2. Learner, exactly

Run a fresh copy in each half. Let `n=T/2`, expert class
`W={-1,+1}^b`, and `N=2^b`. Define

`h_w(u)=sign(<w,u_{I_j}>)`, with tie `+1`.

Fix `rho=d^(-1/8)`. In each round of half `j`:

1. Private Shrinking Dartboard (PSD) outputs expert `W_t` using only prior
   sparse loss vectors in that half.
2. Draw `E_t~Bernoulli(rho)` independently of every record and of PSD.
3. If `E_t=0`, play `a_t=h_{W_t}(u_t)u_t`, ignore `Y_t` for all future state,
   and feed PSD the zero vector `L_t=0`.
4. If `E_t=1`, draw `S_t` uniformly from `{-1,+1}`, independently of PSD and
   the record; play `a_t=S_tu_t`; after observing `Y_t`, set `Z_t=S_tY_t` and
   feed PSD
   `L_t(w)=(1-h_w(u_t)Z_t)/2 in [0,1]`.
5. At the block boundary erase the first PSD state and use an independent
   seed and new PSD instance for block two.

For the approximate-DP falsifier, each PSD instance uses Asi--Feldman--Koren--
Talwar (2023), Algorithm 1 with the parameters of Corollary 3, privacy
`(epsilon,delta)`, horizon `n`, and `N` experts. Their Theorem 2/Corollary 3
gives a universal `C` such that, for every oblivious loss sequence,

`B_ope(n,N,epsilon,delta)
 <= C[sqrt(n ln N)
       + n^(1/3) ln^(1/3)(1/delta) ln N/epsilon]`,

provided `epsilon<=1`, `delta>0`, and
`n>=Omega(ln(1/delta))`. The theorem's privacy guarantee is for worst-case
neighboring input loss vectors; only utility uses obliviousness.

The algorithm is computationally exponential in `b` if implemented by
listing all experts. This is legal because the frozen lower quantifies over
all computationally unbounded learners.

## 3. Record-to-loss map and sensitivity

Condition on the exploration coins `(E_t,S_t)`, which are data-independent.

- If `E_t=0`, `L_t=0`; changing `(A_t,Y_t)` has no state effect.
- If `E_t=1`, `L_t` is a deterministic function of `(A_t,Y_t,E_t,S_t)` and
  every coordinate lies in `[0,1]`. It does not depend on PSD's current
  expert because the exploration action uses `S_t`, not `W_t`.
- Replacing one raw record therefore replaces at most one PSD loss vector.
  No numerical Lipschitz shortcut is needed: this is exactly the adjacency
  accepted by PSD's DP theorem.

The bounded binary reward is essential here. There is no unbounded Gaussian
record and no clipping assumption.

## 4. Future-only JDP, line by line

Fix neighboring raw sequences differing at record `r`.

1. Before `Y_r` is consumed, PSD's `W_r` has the same law in both worlds.
   The action `a_r`, which may reveal `A_r`, is not protected for record `r`.
2. Conditional on all data-independent exploration coins, the two PSD input
   streams differ in at most `L_r`, by Section 3.
3. Asi et al. Definition 1 and Theorem 2 imply that the complete future PSD
   expert sequence is `(epsilon,delta)`-DP for that replacement. Their proof
   includes shared internal randomness and data-dependent switches; it is not
   a per-round composition assertion.
4. For every future exploitation round `s`, `a_s` is a deterministic function
   of the private expert `W_s` and the fixed future set `A_s`. For every future
   exploration round, `a_s=S_su_s` is independent of PSD. Hence the complete
   future action suffix is post-processing of the private expert suffix,
   fixed future records, and independent coins.
5. If `r` is in block one, block two uses a fresh state and independent seed,
   so a block-one record has exactly zero influence on every block-two action.
   If `r` is in block two, block-one actions are past outputs.
6. The two PSD mechanisms use disjoint record blocks. For any single-record
   replacement, only one component distribution changes; multiplying by the
   identical other-block law preserves the same `(epsilon,delta)` inequality.
   This is parallel composition, so privacy budgets are not added.
7. Averaging the conditional inequality over the data-independent exploration
   coins preserves it.

Therefore the learner is future-only `(epsilon,delta)`-JDP. The argument also
shows why a shared seed across the two blocks is not used. No output
perturbation, planning oracle, or private switch-time release is hidden.

## 5. Utility coupling

For analysis, independently pre-sample latent `Z_t` with mean `mu_t` and set
the observed reward to `Y_t=sigma_t Z_t`, where `sigma_t` is the played sign.
This is exactly the frozen Bernoulli reward law. Define the latent full loss

`ell_t(w)=(1-h_w(u_t)Z_t)/2`.

The sparse input is `L_t=E_t ell_t`; on a nonexploration round it is zero.
Conditional on the complete `E,Z` streams, this is an oblivious `[0,1]^N`
loss sequence, so the PSD utility theorem applies to every row permutation.

Let `v_j` be the true block expert. Since
`h_{v_j}(u_t)mu_t=|mu_t|`,

`E_Z[ell_t(w)-ell_t(v_j)]
 =( |mu_t|-h_w(u_t)mu_t )/2`.

Because `E_t` is independent of `W_t` and the current latent reward,

`rho/2 * E[R_policy,j]
 = E sum_{t in j} E_t[ell_t(W_t)-ell_t(v_j)]
 <= B_ope(n,N,epsilon,delta)`.

The inequality uses `min_w sum L_t(w)<=sum L_t(v_j)`. Actual exploitation
occurs on only the `E_t=0` rounds and hence contributes at most
`2 B_ope/rho` in expectation.

On an exploration round the random sign has expected pseudo-regret `|mu_t|`.
The exact cube bound in `FINITE_FAMILY.md` gives

`G:=sum_t |mu_t| <= T gamma/sqrt(m)`.

Thus, uniformly over every family member,

`B_priv <= (4/rho) B_ope(T/2,2^b,epsilon,delta)
           + rho T gamma/sqrt(m)`.

The terms correspond respectively to statistical/private PSD regret and
exploration. PSD's published bound already includes switching/privacy and bad
events. There is no cross-block term because of the exact reset.

## 6. Strict little-o certificate

Take the legal infinite sequence

`d=4k`, `T=2^d`, `epsilon=1`, `delta=1/(100T)`,
`rho=d^(-1/8)`.

Here `b=d/4`, `ln N=Theta(d)`, and `ln(1/delta)=Theta(d)`. The frozen target is

`X=d^(3/4)sqrt(T)`.

The three normalized terms are

1. exploration:
   `rho T gamma/(sqrt(m)X)=O(d^(-1/8))`;
2. nonprivate PSD component:
   `rho^(-1)sqrt(Td)/X=O(d^(-1/8))`;
3. private PSD component:
   `rho^(-1)T^(1/3)d ln^(1/3)(100T)/X
    =O(d^(17/24)2^(-d/6))`.

All tend to zero. The condition
`T/2>=Omega(ln(1/delta))` holds eventually. Therefore

`sup_(U,v) E[R_T]=o(d^(3/4)sqrt(T))`.

For every universal positive lower-bound constant, including `c_0=2^-12`,
the upper is eventually smaller. This is an asymptotic theorem certificate;
no unknown big-O constant affects the conclusion.

## 7. Disposition

The frozen exact-family lemma is false. The result says nothing about another
hard family, the pure-DP-only subproblem, an adaptive context adversary, or a
different parameter scaling.

