# Immutable CA-F03 Target

## Status and byte identity

This document is a read-only transcription and scope lock, not a theorem
revision. The controlling card is the `6612`-byte UTF-8 slice beginning at
byte offset `12671` of `ideas/critadam_f0/FORMULATION_CARDS.md`, SHA-256
`FAFF90F65607DF5859B00922F4D1381CD1FDE16079E08E2E6DF35379415896D4`.

## Objective class

For `d>=1` and `L0,L2,Delta>0`, `F2(L0,L2,Delta)` contains pairs `(f,x1)`
such that:

- `f:R^d->R` is finite and `C1` on the full domain;
- its gradient is locally absolutely continuous along lines;
- `f_* = inf_x f(x)>-infinity`;
- `f(x1)-f_*<=Delta`;
- for almost every `x`,

```text
||nabla^2 f(x)||_op <= L0 + L2 ||nabla f(x)||_2^2.
```

Set `kappa=L2 Delta`. The theorem is uniform over the complete class and all
positive `kappa`; the verified constant-step-GD comparison is made on
`kappa>=10`.

## Exact Adam rule

Initialize `m0=v0=0`. For `t>=1`, with `g_t=nabla f(x_t)`, use

```text
m_t     = (9/10)m_{t-1} + (1/10)g_t,
v_t     = (999/1000)v_{t-1} + (1/1000)g_t^{odot 2},
mhat_t  = m_t/[1-(9/10)^t],
vhat_t  = v_t/[1-(999/1000)^t],
lambda  = epsilon,
eta_t   = epsilon/[64 L0(1+kappa)sqrt(t)],
x_{t+1} = x_t-eta_t mhat_t/(sqrt(vhat_t)+epsilon)
```

with all vector operations in the final line coordinatewise.

For every `0<epsilon<=sqrt(L0 Delta)`, define

```text
R = max{1,L0 Delta/epsilon^2},
T_F03 = ceil(2^20 d^2(1+kappa)^4 R^2).
```

## Immutable aspirational conclusion

```text
min_{1<=t<=T_F03} ||nabla f(x_t)||_2 <= epsilon
```

for every `(f,x1) in F2(L0,L2,Delta)`. This remains
`ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED`.

## Forbidden drift

PD1 cannot change the constants, powers, denominator, bias correction,
stabilizer, schedule, horizon, accuracy range, deterministic quantifier,
objective class, or comparator. It cannot add clipping, projection, line
search, restart, bounded gradients, PL, coordinatewise smoothness, a safe
first step, an invariant sublevel set, a small-gap condition, or a restricted
family conclusion.

