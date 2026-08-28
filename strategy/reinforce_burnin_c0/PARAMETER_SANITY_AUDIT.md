# RBF-C0 Parameter-Sanity Audit

## 1. Minimal legal instance

Take `H=S=1`, two actions `a*` and `a0`, deterministic rewards
`r(a*)=1`, `r(a0)=0`, equal initial logits, and any fixed `eta>0`. Then
`Delta_*=1`, the sole state is reachable with `p_*=1`, and the `H=1`
REINFORCE update equals the source's stochastic-gradient bandit update.
Write

`z_t=theta_t(a*)-theta_t(a0)`, `p_t=pi_t(a*)=1/(1+exp(-z_t))`.

No probabilistic approximation is used below.

## 2. SE-1: exact update and pathwise speed limit

If `a*` is sampled, the two logits change by

`theta_{t+1}(a*)-theta_t(a*)=eta(1-p_t)` and

`theta_{t+1}(a0)-theta_t(a0)=-eta(1-p_t)`,

so

`z_{t+1}-z_t=2 eta(1-p_t)<=2 eta`.

If `a0` is sampled, its deterministic reward is zero and `z` does not move.
Consequently, on every sample path,

`0<=z_t-z_0<=2 eta t`.

More generally, bounded rewards in `[0,R]` give
`|z_{t+1}-z_t|<=2 eta R`; the chosen normalized instance sets `R=1`.

## 3. SE-2: unavoidable small-step transient

Because `z_0=0`, moving from `p_0=1/2` to `p_t>=3/4` requires
`z_t>=log 3`. The pathwise speed limit implies

`t >= log(3)/(2 eta)`.

Thus any regime that entails a fixed nontrivial optimal-action probability
has an unavoidable `Omega(eta^{-1})` transient. This is an elementary
consequence of the exact update, not a new lower-bound program.

## 4. SE-3: relation to Robertson Appendix E

Appendix E does **not** define its `tau` as the first hitting time of
`p_t>=3/4`, so it would be too strong to identify the source's random `tau`
with the hitting time above. The source instead chooses `tau` only after a
martingale progress term dominates its conditional noise; Theorem E.2 also
waits until return means are within `Delta/3`, and Theorem E.3 waits until
stagewise `Q^{pi_t}` values are within `Delta/3` of `Q^*`.

Accordingly, SE-2 is a necessary transient for fixed performance
neighborhoods, but SE-3 alone does not prove that the source's syntactic
`tau` is at least that hitting time. The frozen positive finite-sample schema
is tested independently in SE-5, so no unstated equivalence of stopping times
is needed.

## 5. SE-4: frozen `B_R3` has the wrong small-eta limit

On any fixed admissible instance and confidence level,

`B_R3(eta)=ceil(K exp(16 eta H R))`

for a finite positive `K` independent of `eta`. Hence

`lim_{eta->0+} B_R3(eta)=ceil(K)`

up to the immaterial one-sided ceiling convention. This cannot control a
fixed performance-neighborhood entrance time uniformly over every fixed
`eta>0`, because SE-2 diverges as `eta^{-1}`. This already defeats the Card's
intended interpretation of `B_R3` as the whole endogenous transient law.

## 6. SE-5: direct contradiction of the frozen positive theorem schema

The contradiction below does not assume that Appendix-E `tau` equals a
probability hitting time.

Fix `delta=1/4`, the minimal instance above, and arbitrary proposed universal
constants `c_1,c_2`. For `0<eta<=1`, monotonicity gives a finite uniform bound

`B_R3(eta)<=B_bar:=B_R3(1)`.

Choose `T>=B_bar` so large that

`c_1 B_bar/T + 2 c_2 log(8T/delta) log(eT)/T < 1/4`.

Such a finite `T` exists because both terms vanish. Now choose

`0<eta<=min{1, log(5/3)/(2T)}`.

For every `t<=T`, the pathwise speed limit yields
`z_t<=log(5/3)`, hence `p_t<=5/8`. Therefore every iterate has value gap at
least `3/8`, and

`Reg_avg(T)>=3/8`

on every sample path. Yet `T>=B_R3(eta)` and the frozen theorem's right-hand
side is less than `1/4` by construction (using `B_R3>=1` to upper-bound its
logarithm). The claimed event has probability zero, contradicting the
required probability at least `3/4`.

This is a quantifier contradiction for the exact frozen schema, not a failed
numerical search.

## 7. Mandatory Residual-B verdict

`FROZEN B_R3 SCHEMA INVALID — SMALL-ETA QUANTIFIER FAILURE`

No `eta^{-1}` term is added and no repaired formula is proposed. Residual A
remains logically separate.

## 8. Other parameter boundaries

- **`eta->infinity`.** The source's one-step logit displacement is at most
  `eta R` per coordinate, and its crossing analysis contains factors on the
  scale of `exp(2 eta R)`. Large rates can create long over-commitment and
  variance-heavy plateaus. An exponential-in-`eta H R` upper side is
  dimensionally plausible, but the frozen exponent `16` is unproved.
- **`p_*->0`.** Deep state-action visitation requires multiplying adaptive
  stagewise reachability. Any quantile must deteriorate, potentially sharply;
  `p_*^{-2H}` is neither validated nor contradicted here.
- **`Delta_*->0`.** Appendix E explicitly waits for errors below a fraction
  of the gap. Divergence is necessary when a positive ordering margin
  vanishes; the frozen fourth power is not source-derived.
- **`H->infinity`.** Return magnitudes, visitation, and backward-induction
  error propagation all worsen. The polynomial `H^6` and interaction with
  reachability are unproved.
- **Initialization.** With initial logit difference `z_0`, reaching a target
  `z_tar>z_0` needs at least `(z_tar-z_0)_+/(2 eta R)` steps. A scalar logit
  range is relevant, but the factor `(1+R+L_0)^2` has no established source
  derivation.
- **Deterministic rewards.** The small-eta failure persists without reward
  noise, so concentration cannot repair it.
- **Bandit `H=1`.** The failure occurs in the smallest native subclass; no
  multi-stage subtlety is needed to kill Residual B.
- **Multi-stage reachability.** Even after a bandit transient is quantified,
  converting it to predictable visits at every reachable state and then to
  explicit stagewise `Q` convergence is an additional obligation.

The dimensional template `eta^{-1}+exp(C eta H R)` captures a necessary
two-sided sanity pattern only. It is not a theorem, a repaired `B_R3`, or an
authorized formulation.
