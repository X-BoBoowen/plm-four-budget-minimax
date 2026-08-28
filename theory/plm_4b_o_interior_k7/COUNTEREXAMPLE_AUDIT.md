# Frozen Falsifier and Counterexample Audit

| Attack | Analytic finding | Exact/high-precision diagnostic | Verdict |
|---|---|---|---|
| atomwise common reference | `Delta a_u u=b_u eta` on side atoms; both zero at `u=0` | exact Fraction and 120-digit fixtures; perturbed atom rejected | survives |
| `gamma^2` label leakage | both labels use identical treatment law; common identity retains `v0+gamma^2` exactly | near-zero and near-saturation fixtures | survives |
| zero/negative reference | side relative tilt at most `1/1536`; zero atom positive | all fixtures positive | survives |
| missing label-1 outcome term | `1+r Delta u/A` cancels exactly, giving `h_1=b_u/a_u` | deliberately perturbed `h_1` rejected | survives |
| kernel order | `K_0<=t^2/9`, `K_1<=t^2/256` | G1/G2 diagnostics agree | survives |
| exponential class budget | `log(32p^2)<=258nt^2`; all-radii ratio `<=23t/384` | large-log fixture finite | survives |
| outcome approximation | `eta=(a wedge t)/256<=a` | zero and extreme ratios checked | survives |
| target scale | explicit `c_Delta,rho>0` | boundary fixtures | survives |
| singleton variance interval | exact variance `v0` | exact channel moments | survives |
| `v0` boundaries | fixed interior tuples legal; constant may degenerate only toward saturation | 120-digit endpoint approaches | survives; non-hit not proof |
| zero/asymmetric budgets | target or correct truncated scale obtained | `a=0,t=0,a<<t,a>>t` | survives |
| `n=1,16,t^2=q` | native-q or exact `Nt^2=8` branch | explicit fixtures | survives |
| Q1 outer pair | one public pair per lower certificate; estimator infimum remains inside | structural audit | survives |
| false P/O symmetry | O uses common propensity, outcome approximation, and exact cancellation; K6 uses different means and a different kernel | file-level comparison | distinct |

No legal strict-interior target counterexample was found. That non-hit is not
used as proof; the positive result rests on the displayed analytic
certificates. The falsifier found no need for a stronger assumption and no
protocol drift.

