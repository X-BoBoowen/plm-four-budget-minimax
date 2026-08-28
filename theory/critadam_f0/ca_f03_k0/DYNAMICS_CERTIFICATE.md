# Dynamics Certificate: Uniform Polynomial Hitting on the Frozen Family

## Certificate and scope

For every real `kappa>=10`, the exact frozen Adam trajectory on the clipped-
tangent family satisfies

```text
tau_kappa<=P_0(kappa):=ceil(2^18(1+kappa)^2)<T_kappa.    (C-P)
```

This is an `EXACT_ANALYTIC` family certificate. It is not inferred from the
four locator trajectories.

## Step 1: base cap after the first update

Set `q=1+kappa` and

```text
G_0=65q,  t_0=ceil(4000kappa).
```

`FIRST_STEP_ANALYSIS.md` gives `g_s<=g_2<G_0` for every pre-hit `s>=2`.
For `t>=2`, the raw second moment obeys

```text
v_t
 <=0.001(0.999)^(t-1)M^2
   +G_0^2[1-(0.999)^(t-1)].                       (2)
```

At `t=t_0`, use `(0.999)^n<=exp(-n/1000)`,
`M^2<exp(2kappa)`, and `t_0>=4000kappa` to obtain

```text
0.001(0.999)^(t_0-1)M^2<0.001exp(-2kappa+0.001)<1.
```

Also `1-(0.999)^t_0>1-exp(-40)`. Since `G_0>700`, division by the bias-
correction factor yields

```text
vhat_t0<2G_0^2.                                   (3)
```

If stationarity occurred before `t_0`, the certificate is already complete.

## Step 2: dyadic phase adaptation

Define `G_j=G_0/2^j` and let `J` be the unique integer with
`1<G_J<=2`. There are at most `J+1<=8kappa` phases for `kappa>=10`.

Assume a phase with cap `G` has `vhat<=2G^2`. While `g>G/2`, this bound is
forward invariant under the second-moment recursion, and `(D-lower)` gives
`q_t>1/4`.

When the trajectory first reaches `g<=G/2`, set `G'=G/2` and reserve
`W=3000` moment-adaptation iterations. At the crossing, raw
`v<=2G^2=8G'^2`. During the wait, all gradients are at most `G'`, so

```text
v_after<= [1+7(0.999)^W]G'^2
       <= [1+7exp(-3)]G'^2
       <(23/16)G'^2.
```

All such times exceed `t_0>=40000`, so bias correction multiplies this by
less than `1/[1-exp(-40)]`; therefore

```text
vhat_after<2G'^2.                                 (4)
```

Motion during a wait is positive and can only help. If stationarity occurs
during a wait, stop.

## Step 3: active-motion count

Let

```text
N=P_0(kappa)=ceil(2^18q^2).
```

For every active (non-adaptation) pre-hit step with index at most `N`,
`q_t>1/4` and hence

```text
x_t-x_{t+1}
 >1/[256q sqrt(N)].                               (5)
```

The total spatial distance from any positive pre-hit point to the
stationarity boundary is less than

```text
a-pi/4<pi/4.
```

Thus at most

```text
A=ceil(64 pi q sqrt(N))
```

active steps can occur without hitting.

## Step 4: budget closes strictly below `N`

Because `sqrt(N)<=513q`, `pi<22/7`, and `q>=11`,

```text
A <104000q^2.
```

The base period plus all phase waits is at most

```text
ceil(4000kappa)+3000(J+1)
 <=28000kappa+1
 <2550q^2.
```

Therefore every pre-hit iteration would be exhausted before

```text
104000q^2+2550q^2 <107000q^2
 <2^18q^2<=N.
```

Contradiction. The trajectory must enter `|x_t|<=pi/4` by `N`.

Finally,

```text
P_0(kappa)=ceil(2^18q^2)
 <ceil(2^20q^4 kappa^2)=T_kappa
```

for every `kappa>=10`.

## C-N result

The exact C-P certificate covers every `kappa>=10`; hence no member of this
frozen family can satisfy the C-N full-horizon nonstationarity predicate. The
locator non-hit question is superseded by the analytic family result, not by
finite search.

## Scientific boundary

The proof uses one-dimensional order, positivity, the monotone tangent cell,
and the exact clipped geometry. It does not prove `CB-F03`, does not cover an
arbitrary member of `F2`, and does not establish the immutable full-class
`CA-F03` theorem.
