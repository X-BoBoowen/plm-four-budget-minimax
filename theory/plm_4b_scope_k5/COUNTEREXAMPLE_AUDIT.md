# K5 Counterexample Audit

This audit treats analytic contradictions as controlling evidence. No search
non-hit is used as support for a theorem.

## Attack ledger

| Attack | Exact witness or implication | Result |
|---|---|---|
| Empty-class leakage | `v_->B0^2` contradicts `E[u^2|X]<=B0^2` | E is law-empty and cannot contribute a statistical rate |
| Saturation called empty | `T=u=+-B0`, `pi=mu=beta=0`, and `Y=0` is legal at `v_-=B0^2` | Refuted; S is nonempty |
| Keep some nuisance terms on S | Every legal S law has `beta=E[TY]/B0^2`; the empirical moment has risk `O(n^-1/2)` | Refuted for every budget cell with a nonvanishing proposed interaction term |
| Saturation lower violates envelopes | The K5 two-label family has probabilities in `[7/16,9/16]`, `|Y|=B0/2`, `|epsilon|<=9B0/16`, and exact variance `B0^2` | No violation |
| Lower uses the wrong minimax quantifier | The native singleton pair is one legal member of the outer pair supremum, while the estimator upper is constructed for each fixed public pair before taking that supremum | No quantifier exchange |
| Three-point masses become negative on I | For `|m|<=M_rho`, `p0>=0` follows from `v0+M_rho^2<=L_rho^2`; `p_+,p_->=0` follows from `L_rho M_rho<=v0` | Refuted analytically |
| Three-point residual leaves the envelope | `|T|<=L_rho` and `|u|<=L_rho+M_rho<B0` | Refuted analytically |
| Strict interior is not necessary for nonzero mean slack | At variance `B0^2`, conditional saturation and the shared treatment envelope force `m=pi=0` | Refuted under the frozen shared envelope |
| Slack secretly depends on a hard-family label | `v0`, `L_rho`, and `M_rho` depend only on `rho` | Refuted |
| Slack proves the four-budget lower | It contains no outcome channel, mixture normalization, Gram bound, divergence, or testing reduction | **Attack succeeds** against any such claim; the lower remains unproved |
| Old P transfers by rescaling | Its two labels have different residual variances before any common rescaling | **Attack succeeds**; old P is inadmissible |
| Old O automatically transfers | Its common variance changes with the budget amplitude and need not lie in an arbitrary prescribed interval | **Attack succeeds**; new interval placement is required |
| Source inherited lower automatically transfers | Retained source text does not expose a hard pair with the current exact interval/support/M1 interface | **Attack succeeds**; source assumptions are not a transfer certificate |

## Independent recomputation of the S testing family

For one observation, conditioning on either treatment sign gives Bernoulli
parameters `1/2+delta` and `1/2-delta` in opposite order. Therefore

```text
KL(P_+||P_-)
=2 delta log((1+2 delta)/(1-2 delta))
<=16 delta^2
```

for `delta<=1/4`. With `N=2n` and `delta=1/(16 sqrt(n))`, tensorization gives
`KL<=1/8`, hence `TV<=1/4`. Thresholding any estimator at zero then yields
expected absolute risk at least `3/(128 sqrt(n))`. This recomputation uses no
source lower theorem.

## Counterexample verdict

The admitted saturation tuple remains a certified counterexample to the old
universal formula. No analytic scope-level counterexample was found to the
claim that I admits a positive fixed-variance mean channel. That latter fact
is only a feasibility theorem and is not evidence that the conjectured
interior four-budget lower is true.

