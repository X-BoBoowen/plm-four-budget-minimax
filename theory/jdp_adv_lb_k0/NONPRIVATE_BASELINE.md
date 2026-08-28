# JDP-ADV-LB-K0 Same-Family Nonprivate Baseline

Status: `EXACT REDUCTION + STANDARD HEDGE BOUND`

## 1. Full-information reduction

Work separately in each half. Let the expert class be
`W={-1,+1}^b`, and define

`h_w(u)=sign(<w,u_{I_j}>)`, with ties mapped to `+1`.

At round `t`, Hedge selects `W_t`, the bandit action is
`a_t=h_{W_t}(u_t)u_t`, and after observing `Y_t` define

`Z_t=h_{W_t}(u_t)Y_t`.

Then `Z_t in {-1,+1}` and
`E[Z_t | H_{t-1},u_t]=mu_t=<theta_v,u_t>`, independently of the chosen
expert. The full loss vector

`ell_t(w)=(1-h_w(u_t)Z_t)/2 in [0,1]`

is observable after one bandit reward. The true block sign `v_{I_j}` is an
expert and satisfies `h_v(u_t)mu_t=|mu_t|`, including harmless zero-margin
ties.

For any selected `w`,

`E[ell_t(w)-ell_t(v) | H_{t-1},u_t]
 =( |mu_t|-h_w(u_t)mu_t )/2`.

## 2. Uniform regret

The exponential-weights/Hedge potential proof for losses in `[0,1]` gives

`E[sum_{t in half} ell_t(W_t)-min_w sum_{t in half}ell_t(w)]
 <= sqrt(2 (T/2) ln(2^b))`.

Since the hindsight minimum is no larger than the true expert's realized
loss, the expected bandit pseudo-regret over two halves is at most

`B_np <= 4 sqrt((T/2)b ln 2)=O(sqrt(dT))`.

The bound is uniform over every within-half permutation and every `v`. It uses
no lookahead, covariance prefix, or stochastic-context assumption.

## 3. Strict separation regime

On `d=4k`, `T=2^d`, `epsilon=1`,

`B_np/[d^(3/4)sqrt(T)] = O(d^(-1/4)) -> 0`.

Thus the same family has a genuine nonprivate scale strictly below the frozen
target. The eventual private falsification is not explained by ordinary
nonprivate impossibility.

