# Small-Sample and Boundary Audit

The branch partition is exhaustive:

| Branch | Certificate |
|---|---|
| `n>=16`, `t^2>=q_n`, positive target | K7 fuzzy-mixture lower |
| `n>=16`, `t^2>=q_n`, zero target | risk nonnegativity |
| `t^2<q_n` | K6 native-q lower and `t(a wedge t)<=t^2` |
| `n<16` | K6 native-q lower and `t(a wedge t)<=1<=4q_n` |

At `n=16` and `t^2=q_n`, `Nt^2=8` exactly, so the nonparametric certificate
applies without an open-boundary gap. At `n=1`, `q_n=1` and the small-sample
comparison applies.

At `a=0` or `t=0`, the target term, `eta`, and `Delta` are zero. No division
by a zero budget occurs. For `a<<t`, the gap is proportional to `ta`; for
`a>>t`, it is proportional to `t^2`, exactly as `t(a wedge t)` requires.
The public pair remains valid for every `s,b`, including their zero faces.

For every fixed `0<v0<B0^2`, `M>0` and `c_O,rho>0`. As
`v0` approaches `B0^2`, `M` and the certified constant may tend to zero;
uniformity across tuples is not claimed. As `v0` approaches zero, every
fixed tuple remains legal, and high-precision fixtures verify the formulas;
again the analytic inequalities, not this non-hit, provide the certificate.

Singleton intervals `[v0,v0]` are covered because the treatment residual
variance is exactly `v0`. Saturation `v0=B0^2` is excluded and remains the K5
parametric regime.

