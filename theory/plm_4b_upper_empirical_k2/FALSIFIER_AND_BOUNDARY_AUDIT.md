# Falsifier and boundary audit

Finite checks below are falsifiers only. Continuous validity comes from the
displayed inequalities in the proof certificates.

| Attack | Construction | Result and first controlling reason |
|---|---|---|
| \(s=0\) | outcome stochastic budget zero | survives: joint floor is \(C_\rho h_n>0\); a legal public difference class still obeys its declared complexity field |
| \(d/r\to\infty\) | take \(r=h_n\downarrow0\) while \(d\) stays constant order | standalone \((d/r)w_z\) would fail; it is absent from final loss. The surviving \((ad/r)w_z\) and \((d/r)w_z^2\) obey (O.13)/(R.14)--(R.15) |
| \(r=h_n\) | zero or subcritical declared stochastic budget | survives by \(h_n^2\le2q\), \(q/r\le C_\rho\), and positive localization |
| \(z=1\) | lower concentration endpoint | assigned exactly to \(A(1)\) in layer cake |
| \(z=c_\rho n\) | upper concentration endpoint | included once in the certified interval; clipping controls only the strict upper tail |
| \(n=1\) | all budgets, either \(c_\rho n<1\) or not | if the interval is empty, \(q=1\) and clipping pays a fixed multiple of \(q\); otherwise the fixed-\(z\) proof applies |
| \(a=0\) | exact outcome approximation | \(ad\) and \((ad/r)w_z\) vanish; no division by \(a\) occurs |
| \(x=y\) | orientation tie | assigned once to O because O uses \(x\le y\) and R uses \(y<x\) |
| denominator near floor | \(D_0\downarrow v_-/2\), \(D\downarrow v_-/2\) on good event | projection is one-Lipschitz; equality is legal and denominator inverse remains at most \(2/v_-\) |
| constant-function class | represented finite-dimensional class satisfying its declared budget | scalar or constant Rademacher direction is \(O(R/\sqrt n)\) and is covered by the \(h_n\) floor; an illegal class violating its declared budget is not a counterexample |
| \(f=-\gamma\pi_0\) | exact cancellation of conditional mean | \(\|\gamma T+f\|_2^2=v\gamma^2\); exact rational test passes |
| countable dense but nonclosed class | infimum not attained in public class | first-within-\(\tau_n\) represented optimizer and deterministic comparator slack suffice; no closure or exact minimizer is used |
| safe-radius equality | \(\bar s=\eta\) or \(\bar t=\eta\) | safe predicate includes equality; fallback receives only the strict complement |
| all-zero budgets | \(a=s=b=t=0\) | \(r\asymp h_n>0\), O owns the orientation tie, and every integrated correction is \(O_\rho(q)\) |

## Exact-arithmetic falsifier record

The standard-library rational suite checks:

- exact cancellation and curvature at a two-atom law;
- the original false \(r^2\)-only population calibration bound at
  \(r=0,w_z=1/4\);
- exact exposure of \((d/r)w_z\) in the objective norm;
- source-map inclusion of \((ad/r)w_z\) and \((d/r)w_z^2\), and exclusion of
  standalone \((d/r)w_z\), \((d/r)w_z^3\), and
  \(\lambda^{-1}w_z^2\);
- 576 O-safe and 448 R-safe rational budget cells;
- O tie/all-zero cells and strict R cells;
- large-\(d/r\) cells with \(q=1/256\);
- certified-window boundaries \(n=1,2,15,16\) for \(c=1/16\).

The exhaustive grid over its declared finite set has worst normalized ratio
\(1296/257\) on O and \(88/17\) on R, both below the deliberately loose test
ceilings. These constants are diagnostic and are not used in the theorem.

## Falsifier verdict

No certified counterexample to the repaired implications was found. This
non-hit is not affirmative evidence; the affirmative certificate is the
continuous curvature, objective, source-map, and absorption derivation.

