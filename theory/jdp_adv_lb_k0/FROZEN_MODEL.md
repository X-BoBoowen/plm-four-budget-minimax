# JDP-ADV-LB-K0 Frozen Normalized Model

Status: `EXACT SYMBOLIC — CONSISTENT`

## 1. Interaction and access

The horizon `T` is known. At round `t`, an oblivious adversary has already
fixed an unordered two-vector set `A_t={-u_t,+u_t}` with `||u_t||_2=1`.
The learner sees `A_t`, chooses `a_t in A_t`, then sees only
`Y_t in {-1,+1}`. It has no access to future sets or counterfactual rewards.

For a deterministic canonical orientation `c(A)` (choose the member whose
first nonzero coordinate is positive), write `u_t=c(A_t)` and
`a_t=sigma_t u_t`. The reward law is

`P_theta(Y_t=1 | H_{t-1},A_t,a_t)=(1+sigma_t mu_t)/2`,

where `mu_t=<theta,u_t>`. The frozen norm conditions make this a probability.
Equivalently, one may couple a latent `Z_t in {-1,+1}` with
`P(Z_t=1)=(1+mu_t)/2` and set `Y_t=sigma_t Z_t`. This coupling is used only
for utility analysis; `Z_t` is not extra learner input.

## 2. Privacy

The private record is exactly `x_t=(A_t,Y_t)`. Replacement adjacency changes
one `x_t` and fixes every other record. The protected output for that record is
only the future action suffix `a_{t+1:T}`. Thus the required inequality is

`P(a_{t+1:T} in E)<=exp(epsilon)P'(a_{t+1:T} in E)+delta`

for every neighboring pair and measurable future event. The current and past
actions are excluded. The allowed range is
`epsilon in (0,1]`, `delta in [0,epsilon/(100T)]`.

Privacy is distribution-free: the proof must hold for every bounded realized
replacement record, not merely in expectation under the Bernoulli model.

## 3. Loss and learner class

Expected pseudo-regret is

`E[R_T]=E sum_t (|mu_t|-sigma_t mu_t)`.

The expectation is over all learner coins and Bernoulli rewards. Learners are
causal and may be computationally unbounded. The model is horizon-aware; no
anytime claim is made.

## 4. Boundary audit

- `K=2` exactly; no dominated-action padding is used.
- `d` is divisible by four and at least eight along the decisive sequence.
- `||theta||_2<=1`, `||u_t||_2=1`, and `|mu_t|<=1/2` are checked in
  `FINITE_FAMILY.md`.
- The context sequence is fixed before all learner randomness. No adaptive
  contexts are introduced.
- Binary bounded rewards give finite replacement sensitivity.
- The model includes pure DP, but a universal-in-`delta` lower lemma is false
  if it fails at any one allowed positive `delta`.

No source-exact status is asserted. This is the independently authorized
normalized K0 model.

