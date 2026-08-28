# Immutable CA-F03 Target for CB-F03-PD2

## Status

This is a read-only scope lock. It does not revise, prove, or strengthen
`CA-F03`. The controlling UTF-8 slice begins at byte offset `12671` of
`ideas/critadam_f0/FORMULATION_CARDS.md`, has length `6612`, and has SHA-256
`FAFF90F65607DF5859B00922F4D1381CD1FDE16079E08E2E6DF35379415896D4`.

## Native class

For every `d>=1` and `L0,L2,Delta>0`, the theorem quantifies over every
`(f,x1)` such that:

- `f:R^d->R` is finite, lower bounded, and `C1`;
- `grad f` is locally absolutely continuous along line segments;
- `f(x1)-f_*<=Delta`, where `f_*=inf_x f(x)` need not be attained;
- almost everywhere,

```text
||Hf(x)||_op<=L0+L2||grad f(x)||_2^2.
```

Write `kappa=L2 Delta`. No compact sublevel set, gradient cap, PL condition,
convexity, separability, radial symmetry, coordinatewise smoothness, or
critical point is supplied.

## Exact deterministic Adam rule

```text
m_0=v_0=0,
g_t=grad f(x_t),
m_t=(9/10)m_{t-1}+(1/10)g_t,
v_t=(999/1000)v_{t-1}+(1/1000)g_t^{odot2},
mhat_t=m_t/[1-(9/10)^t],
vhat_t=v_t/[1-(999/1000)^t],
eta_t=epsilon/[64L0(1+kappa)sqrt(t)],
x_{t+1}=x_t-eta_t mhat_t/(sqrt(vhat_t)+epsilon).
```

All last-line operations are coordinatewise. The stabilizer is exactly
`epsilon`; the algorithm has no clipping, projection, restart, line search,
or adaptive schedule.

## Horizon and conclusion

For every `0<epsilon<=sqrt(L0 Delta)`, define

```text
R=max{1,L0 Delta/epsilon^2},
T_F03=ceil(2^20 d^2(1+kappa)^4 R^2).
```

The immutable aspirational conclusion is

```text
min_{1<=t<=T_F03}||grad f(x_t)||_2<=epsilon.
```

It remains `ASPIRATIONAL / UNPROVED / NOT NOVELTY-AUDITED`.

## Drift prohibition

PD2 cannot modify an algorithm constant, theorem constant, exponent,
quantifier, class clause, accuracy range, or horizon. It cannot replace the
full class by a one-dimensional, separable, radial, convex, small-`kappa`, or
bounded-gradient subclass. A design obstruction is recorded against the
probe design; it is not repaired in place and does not itself falsify the
theorem.

