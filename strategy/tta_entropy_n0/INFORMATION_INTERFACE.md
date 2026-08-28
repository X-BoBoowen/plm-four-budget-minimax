# TTA-ENTROPY-N0 Frozen Information Interface

**Freeze time:** `2026-08-11T18:46:57.6502148+08:00`  
**Status:** `FROZEN PRE-OBSERVATION`

## World and fixed predictor

A world is `W=(P_S(X,Y),P_T(X,Y),f,U)`. The covariate space may be finite.
The trained binary predictor is the fixed function family

`f_theta(x)=sigma(theta z(x))`, with public `theta_0=1`,

and the update rule `U` is the public entropy-quantile-matching rule frozen in
the reconstruction. Within a world, `P_T(Y|X)=P_S(Y|X)`. No claim ranges over
arbitrary adaptation algorithms.

## Primary certificate observation

At the population boundary the certificate observes

`O_2=(f,U,S_cal, Law_T(Q))`, where `Q=f_1(X)` and

`S_cal=(Law_S(Q), {E_S[Y|Q=q]: q in supp Law_S(Q)})`.

Thus the source summary records the prediction-frequency table and exact
groupwise calibration curve, but not the complete labeled source distribution,
atom identities, subtype-conditioned labels, features, gradients indexed by
subtype, or a retained labeled sample. `O_1` replaces `Law_T(Q)` by
`Law_T(h(Q))`, where `h(q)=-q log q-(1-q)log(1-q)`.

The information is deliberately a post-training monitor interface. Its
naturalness, and whether it is too weak to clear the paper floor, are audit
questions rather than premises that can be assumed away.

## Explicitly unavailable information

- Full `P_S(X,Y)` or an indefinitely retained labeled source sample.
- `P_S(Y|X=x)` below the prediction/calibration groups.
- Target labels or target-risk queries.
- A source-to-target matching of atom/subtype identities.
- Localized discrepancy, density-ratio, group, or label-conditioned summaries.
- A certificate-specific intervention or oracle.

The fixed update can act on target examples through `f` as prescribed by `U`,
but the theorem candidate may use only the law recorded in `O_1` or `O_2` to
certify its risk sign. This separation prevents silently granting more
information to the certificate than its definition permits.

## Equivalence and target

Worlds `W,W'` are observation-equivalent at level `j` iff
`Law_W(O_j)=Law_W'(O_j)` as probability laws of the entire observation object.
The target is

`Delta_dot(W)=v(O_j) * (d/dtheta) R_T,W(theta)|_{theta=1}`,

where `v=-L_U'(1)` is the common scalar update direction and
`R_T,W(theta)=E_T[-Y log f_theta(X)-(1-Y)log(1-f_theta(X))]`.

A sign certificate is any measurable
`C: sigma(O_j) -> {-1,0,+1}`. A uniform exact guarantee requires
`C(O_j)=sign(Delta_dot(W))` for every world in the frozen class. A one-sided
no-harm certificate may output `SAFE` only when `Delta_dot(W)<=0`; a
nonvacuous uniform version must accept every world in a declared positive
subclass. Merely always rejecting is not a beneficial-update certificate.

## Stronger-interface audits

The audit must separately test:

1. adding full labeled source data or population `P_S(X,Y)`;
2. adding unlabeled target atom identities/covariates;
3. adding both, which under covariate shift can reveal subtype correctness;
4. adding localized discrepancy or subtype/group information;
5. finite samples of the frozen summaries.

Failure under `O_1` or `O_2` cannot be stated as failure under any stronger
interface unless equality in law is independently verified there.

