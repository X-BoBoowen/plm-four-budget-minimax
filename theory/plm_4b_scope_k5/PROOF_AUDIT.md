# K5 Proof Audit

## Claim-by-claim status

| Statement | Status | Controlling reason |
|---|---|---|
| `E={v_->B0^2}` is law-empty | **PROVED** | conditional second moment cannot exceed `B0^2` |
| S is nonempty | **PROVED** | explicit Rademacher treatment law |
| Every S law has `v=B0^2`, `u=+-B0` equiprobably, and `pi=0` | **PROVED** | equality case of the bounded conditional second moment plus both treatment support points |
| Every S law has `beta=E[TY]/B0^2` | **PROVED** | PLM decomposition and conditional orthogonality |
| S minimax risk is `Theta(q)=Theta(n^-1/2)` for all budget cells | **PROVED** | uniform Borel moment upper plus native all-`n` Le Cam lower in one admissible singleton pair |
| I is exactly the tuple regime admitting a positive uniform propensity-mean interval at one variance in the declared interval | **PROVED** | explicit three-point channel and saturation converse |
| The interior four-budget formula | **VIABLE BUT UNPROVED** | support feasibility is exact, but the component lower certificates are missing |
| T1 is a current theorem | **NO** | its I lower side is aspirational |
| T2 is a current theorem | **NO** | E/S pieces are proved; I piece is aspirational |
| T3 is needed | **NO** | the frozen model already has an exact I/S phase split |

## Saturation upper audit

For each fixed public pair, the learner uses only the sample and public `B0`:

```text
hat beta=clip_[−B0,B0]((2n B0^2)^−1 sum_i T_iY_i).
```

The map is Borel. The unprojected statistic is unbiased by the S identity.
Because `|T_iY_i|<=B0^2`, its variance is at most `1/(2n)`, and projection
onto the known parameter interval cannot increase absolute loss. The same
bound holds before the outer pair supremum. No unknown law quantity or common
estimator across different public pairs is required.

## Saturation lower audit

The two labels share `X`, treatment law, support, public classes, variance,
and envelopes. The outcome channel is normalized and the error has conditional
mean zero. Its divergence tensorizes to at most `1/8` for every `n>=1`.
Singleton public classes have zero approximation and stochastic complexity,
so they satisfy every upper-budget declaration. The lower uses the correct
outer-supremum direction and does not assert hardness for every individual
pair.

## Interior feasibility audit

The three required inequalities are proved uniformly over the whole interval
`|m|<=M_rho`. They imply mass nonnegativity, exact normalization, mean `m`,
second moment `v0+m^2`, residual variance `v0`, and strict treatment/residual
envelope compliance. The construction is independent of labels, budgets, and
sample size. Its amplitude degenerates to zero as the tuple approaches S;
there is no hidden tuple-uniform constant.

## Missing proof obligations

1. P requires an equal-variance outcome channel and a new fuzzy-mixture/Gram
   and testing certificate on the three-point treatment channel.
2. O requires arbitrary-interval placement and a corresponding new raw
   mixture certificate.
3. The anchored-product and common-stochastic components require explicit
   native hard pairs, exact interval placement, M1 membership, and divergence.
4. Only after individual certification may a maximum-to-sum lower assembly be
   audited.

These are lower-side obligations; none is supplied by the certified K3-R1
upper. K5 neither executes nor claims them.

## Evidence separation

- **Analytic certificates:** E/I/S partition, S identification, S upper,
  native S lower, and I three-point feasibility.
- **Imported certificates:** K3-R1 global upper only.
- **Construction skeletons:** interior P and O.
- **Unresolved transfer:** anchored and common-stochastic lower components.
- **Numerical evidence:** none is needed or credited in K5.

## Audit verdict

All frozen Terminal-A scope gates are met, provided the interior formula is
reported exactly as `VIABLE BUT UNPROVED`. The evidence does not support a
submission-ready theorem or manuscript. A single next P proof kernel is a
decision-changing continuation; it is not authorized by K5.

