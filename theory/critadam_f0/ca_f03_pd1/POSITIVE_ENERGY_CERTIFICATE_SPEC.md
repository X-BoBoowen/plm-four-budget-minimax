# Positive Cap-Free EMA-Energy Certificate Specification

## Evidentiary status

Everything below is a probe target marked
`ASPIRATIONAL / UNPROVED / NOT EXECUTED`. It is not a derived inequality.
The route receives no execution authority in PD1 and cannot compensate for a
fatal hostile-route design defect.

## Observable notation

Let

```text
D_t = diag(sqrt(vhat_t)+epsilon),
q_t = D_t^{-1}mhat_t,
s_t = -eta_t q_t,
P_t = sum_i g_{t,i}^2/(sqrt(vhat_{t,i})+epsilon),
U_t = sum_i (mhat_{t,i}-g_{t,i})^2/
            (sqrt(vhat_{t,i})+epsilon),
Psi_t = [1/(2L2)] sum_i log(1+(L2/L0)vhat_{t,i}).
```

All of `g_s,mhat_s,vhat_s,eta_s` for `s<=t` are observed or deterministically
known. `Psi_t` converts a potentially exponential gradient scale into a
quantity linear in its logarithm; `eta_t U_t` charges momentum/current-
gradient misalignment; `f(x_t)-f_*` is used only in the analytical telescope,
not as a learner input.

Define the candidate analysis energy

```text
E_t = f(x_t)-f_* + Psi_t/64 + eta_t U_t/64.
```

## Minimum segment-growth lemma

For `s` fixed and
`u(tau)=||nabla f(x+tau s)||_2`, the required comparison form is

```text
atan(sqrt(L2/L0)u(tau))
 <= atan(sqrt(L2/L0)u(0))
    +sqrt(L0L2) tau||s||_2,
```

whenever the right side is below `pi/2`. The positive route may use this
linewise fact, but the **central bridge itself** must establish the needed
phase margin for every frozen Adam step or replace it by an equally uniform
argument. Assuming the margin, a safe first step, or an invariant sublevel
set is fatal.

## Single central bridge `CB-F03`

The sole positive-kernel target is the following uniform, stagewise
certificate. For every frozen-class trajectory, every `t>=1`, including
`t=1`, the observable EMA terms and the segment comparison jointly satisfy

```text
E_{t+1}-E_t
 <= -(eta_t/64)P_t + 4096 L0 d eta_t^2.             (CB-F03)
```

The proof obligation inside this one bridge is to absorb both

```text
<g_t,mhat_t-g_t> weighted by D_t^{-1}
```

and the exact line-segment curvature remainder

```text
(1/2)[L0+L2 sup_{0<=tau<=1}||nabla f(x_t+tau s_t)||_2^2]||s_t||_2^2
```

into the displayed changes of `Psi_t`, `eta_tU_t`, the progress term, and
the numerical remainder. No term may depend on a gradient maximum, unknown
radius, future gradient, `1/(2-rho)`, or small-`kappa` absorption.

The constants in `CB-F03` are part of the probe target. A proof requiring
larger constants is not automatically accepted: it must still close the
unaltered `2^20` horizon by deterministic summation, or it is a negative
design result rather than a theorem repair.

## Finite positive signal

A positive kernel signal requires both of the following, with no restricted
subclass:

1. certify `CB-F03` for an arbitrary dimension, arbitrary stage, and the
   boundary stage `t=1`, using only the frozen class and observable history;
2. mechanically reduce its sum, together with the fixed EMA algebra, to the
   exact `T_F03` stationarity claim without adding a second nonstandard
   mechanism.

Checking a Riccati cell, a finite horizon, one dimension, bounded gradients,
or small `kappa` is only heuristic. Establishing the segment comparison while
leaving momentum/denominator alignment unresolved is also not a signal.

## Remaining obligations if the signal existed

After `CB-F03`, only source-backed or routine obligations would be allowed:
bias-correction algebra, summation of `eta_t^2`, a weighted-average-to-minimum
conversion, ceiling arithmetic for `T_F03`, scale covariance, and attachment
of the already verified constant-step-GD lower comparator. If any additional
identifiability, geometric, optimizer-specific, or invariant-set theorem is
needed, the single-breakthrough claim fails.

## Present design risk

The denominator normalization bounds individual coordinate moves but does
not by itself provide a dimension-free segment phase margin; at `t=1`, the
move can have norm up to `sqrt(d)eta_1`. `CB-F03` deliberately exposes this
obligation instead of hiding it in a cap. This risk is unresolved because no
proof execution is authorized.

