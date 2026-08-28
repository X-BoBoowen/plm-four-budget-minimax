# K6 Assumption Ledger

| Assumption | Exact role | Frozen or new | Degeneration/cost | Verdict |
|---|---|---|---|---|
| `B0>=3` and common envelopes | probability/envelope constants | frozen | none added | used |
| `0<v_-<B0^2` | makes `M>0` and admits the three-point mean channel | K5 scope | P constant may vanish at saturation | necessary for this theorem scope |
| `v0=v_- in [v_-,v_+]` | exact common residual variance | frozen interval | works for singleton intervals | used |
| finite Walsh covariate model | supplies orthogonal latent coordinates | legal adversarial submodel | dimension grows with `p`, but remains finite | used only for lower witness |
| M1 finite/countable representation | makes the public pair legal | frozen | no computational-size promise | pass |
| all-radii localized complexity | outcome stochastic budget | frozen | certified with actual `p,N,n,gamma,kappa` | pass |
| tuple-dependent lower constant | permits degeneration near I/S boundary | frozen Q1 convention | not uniform over `rho` | pass |

## Change audit

```text
new statistical assumptions = 0
stronger variance assumptions = 0
support replacements = 0
label-dependent variances = 0
budget retunings = 0
computational assumptions = 0
```

The construction works under strict interior alone. It does not require a
quantitative margin `v_-<=(B0-kappa_0)^2`. As `v_-` approaches saturation,
`M` and `c_P,rho` may vanish; this is allowed because the theorem fixes
`rho`. As `v_-` approaches zero, every fixed tuple still has positive
constants. `v_+` and `c_rad` need no extra restriction.

Reviewer-2 may object that the exponentially large public dictionary is
computationally unrealistic. Q1/M1 imposes measurability and finiteness, not
polynomial representation size; adding an efficient-access lower would be a
different theorem and is not claimed.

