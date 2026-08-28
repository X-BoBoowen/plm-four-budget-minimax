# Frozen O Parameterization

Freeze time: `2026-08-23T19:57:58.3135706+08:00`.

Put

```text
v0=v_-
M=min{1/64, v0/(4B0), (B0-sqrt(v0))/4}
L=sqrt(v0)+2M
T in {-L,0,L}
```

and for every `|m|<=M`,

```text
p_+(m)=(v0+m^2+Lm)/(2L^2)
p_-(m)=(v0+m^2-Lm)/(2L^2)
p_0(m)=1-(v0+m^2)/L^2.
```

The nonparametric branch and immutable scales are

```text
n>=16, t^2>=q_n=n^(-1/2)
w=a wedge t
N=2n
A=B0/2
gamma=(M/4)t
eta=w/256
Delta=gamma eta/(v0+gamma^2)
p=ceil(exp(64 N t^2)).
```

For `a,t>0`, `Delta>0`. Before using the route one must certify
`gamma<=M`, `eta<=a`, strict outcome tilts, all envelopes, and

```text
Delta >= c_Delta,rho t(a wedge t),
c_Delta,rho=M/[1024(v0+M^2/16)]>0.
```

The displayed `c_Delta,rho` is a frozen audit candidate, not a pre-certified
result. No constant, support, label, class placement, or exponent may be
retuned after the freeze.

