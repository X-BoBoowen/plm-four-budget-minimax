# Boundary and Falsifier Audit

## Required points

| Attack | Exact outcome | Verdict |
|---|---|---|
| Old \(B_0=64,v_0=1,n=1\) | Old \(d^2=16\), \(\beta^2=16>9\). | Old witness refuted exactly |
| Revised same point | Candidate squares are \(9,16,16\), so \(d^{\star2}=9\), \(\beta=\pm3\). | PASS |
| \(B_0=3,v_0=1,n=1\) | Squares are \(9,9/256,9/256\); \(d^\star=3/16\). | PASS |
| \(B_0\to\infty\), fixed \(v_0\) | Both inherited caps diverge; \(d^\star\to3\). | PASS |
| \(v_0\ll1\) | Variance-adjusted cap diverges; \(d^\star=\min\{3,B_0/16\}\). | PASS |
| \(v_0\uparrow B_0^2\) strictly | Variance cap tends to \(1/16\), never zero. | PASS |
| Target branch strict | \(B_0=64,v_0=1\): \(9<16=16\). | PASS |
| \(B_0/16\) branch strict | \(B_0=3,v_0=1/4\): \(9/256<9/64<9\). | PASS |
| Variance branch strict | \(B_0=3,v_0=4\): \(9/1024<9/256<9\). | PASS |
| \(n=1,2,15,16\) | \(\beta^2=d^{\star2}/n\), while probability and likelihood bounds improve as \(1/n\). | PASS |
| \(\beta=\pm3\) equality | Occurs at target branch, \(n=1\); closed interval permits equality. | PASS |
| Atom probability equality | With variance-cap equality and \(n=1\), conditional masses are exactly \(7/16,9/16\). | PASS |
| Envelope equality | Target equality is legal; \(Y\) uses \(B_0/2\), residual at most \(9B_0/16\); treatment equality is excluded by \(v_0<B_0^2\). | PASS |
| TV worst point | \(K_q=1/(64n)\); exact product value stays below \(1/31\), hence cross TV below \(3/16\). | PASS |

## New counterexample search

The exact-rational sweep used

- \(B_0\in\{3,4,16,48,64,128\}\);
- variances \(10^{-6}\), \(1\), \(B_0^2-10^{-6}\), and \(kB_0^2/16\) for \(k=1,\dots,15\), after exact duplicate removal;
- \(n\in\{1,2,15,16,17,10^6\}\).

All 642 legal cases passed every raw-law and distance predicate. This non-hit is reported only as hostile finite evidence. The continuous-domain certificate comes from the three cap inequalities, not the sweep.

## Cap choice

No cap smaller than the proposed value is required. The \(3\) branch is exactly the missing target-space condition, the variance-adjusted branch controls probabilities/residuals/distance, and the inherited \(B_0/16\) branch is retained to make the correction surgical and preserve every old bound. The latter becomes conservative once the target cap is present, but retaining it cannot invalidate or shrink the stated \(\rho\) domain; it only permits a possibly smaller fixed constant.

Verdict: no new S-002/RN-001 boundary counterexample survives the symbolic constraints.
