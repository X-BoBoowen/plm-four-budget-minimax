# Immutable Adam Recurrence and Monotone-Phase Lemmas

## Exact scaled recurrence

Let `r=1/M`, `h_t=g_kappa(x_t)/M`, `mu_t=m_t/M`, and `nu_t=v_t/M^2`.
With `mu_0=nu_0=0`,

```text
mu_t=0.9mu_{t-1}+0.1h_t,
nu_t=0.999nu_{t-1}+0.001h_t^2,
mhat_t/M=mu_t/(1-0.9^t),
vhat_t/M^2=nu_t/(1-0.999^t),
q_t=[mhat_t/M]/[sqrt(vhat_t/M^2)+r],
x_{t+1}=x_t-q_t/[64(1+kappa)sqrt(t)].
```

This is algebraically identical to the frozen raw recurrence. The validation
suite cross-checks both representations for eight steps at `kappa=10`.

The locator evaluates the positive inner cell using

```text
z_t=pi/2-x_t,  h_t=r cot(z_t),
```

and updates `tan(z_t)` by the exact tangent-addition identity. This avoids
forming `exp(2kappa)` and does not change the recurrence.

## Pre-hit sign and monotonicity

Suppose no iterate through `t` is stationary. Starting from `x_1=a`, every
observed gradient is positive. Hence `mhat_t>0`, `q_t>0`, and `x_{t+1}<x_t`.
The direction bound below gives `q_t<=1`, so every displacement is at most
`1/[64(1+kappa)]<1/704`. Such a step cannot jump from above `pi/4` to below
`-pi/4`. Therefore, until the first hit,

```text
a=x_1>x_2>...>x_t>pi/4,
M=g_1>g_2>=...>=g_t>1.
```

No sign change or outer-cell return is possible before the target is reached.

## Bias-corrected direction upper bound

For lag `j=0,...,t-1`, let

```text
A_j=(1-0.9)0.9^j/(1-0.9^t),
B_j=(1-0.999)0.999^j/(1-0.999^t).
```

Both are probability weights. The ratio `B_j/A_j` increases with `j`, so the
`B` distribution first-order stochastically dominates `A` on lag. Because
the pre-hit sequence `g_{t-j}` is nondecreasing in `j`,

```text
mhat_t=sum_j A_j g_{t-j}
 <=sum_j B_j g_{t-j}
 <=sqrt(sum_j B_j g_{t-j}^2)=sqrt(vhat_t).
```

Consequently

```text
0<q_t=mhat_t/(sqrt(vhat_t)+1)<1.                  (D-upper)
```

This argument explicitly uses bias-corrected normalized weights.

## Direction lower bound after moment adaptation

Past gradients are no smaller than the current gradient, so
`mhat_t>=g_t`. If a phase cap `G>=2` satisfies

```text
g_t>G/2,  vhat_t<=2G^2,
```

then

```text
q_t>= (G/2)/(sqrt(2)G+1)>1/4.                   (D-lower)
```

For the final cap `1<G<=2`, the same conclusion follows from `g_t>1`:

```text
q_t>=1/(sqrt(2)G+1)>=1/(2sqrt(2)+1)>1/4.
```

These bounds are the only dynamic inequalities used in the C-P phase
certificate.

