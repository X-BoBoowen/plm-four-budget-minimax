# K6 Adversarial Falsifier Result

| Frozen attack | Analytic result | Disposition |
|---|---|---|
| Common-reference equality | exact identity at `+-L`; both sides zero at `0` | PASS |
| `eta^2` second-moment leak | canceled by `kappa` and `Delta v0=2eta gamma` | PASS |
| `kappa` breaks complexity | `kappa<=2gamma`; full finite-class bound is below `s` | PASS |
| Zero/negative `Q` atom | `|b_t|/a_t<=s/16`, `c<=s/384`, and `a_0>0` | PASS |
| Kernel not `O(s^2)` | exact G1/G2 values; `K0<=s^2/225`, `K1<=s^2/196` | PASS |
| Frozen `p` conflicts with budgets | same exponential constant controls divergence and finite-class complexity | PASS |
| Target gap vanishes for positive budgets | `Delta=Msw/(512v0)>0` for `s,b>0` | PASS |
| Singleton variance interval | every component has exact variance `v0=v_-` | PASS |
| `v_->0` or `v_->B0^2` | positive per fixed tuple; allowed degeneration at saturation | PASS |
| `b=0,s=0,b<<s,b>>s` | zero faces direct; both orientations of `w=min(b,s)` retained | PASS |
| `n=1,16,s^2=q` | native `q` branch; equality assigned to mixture branch | PASS |
| Q1/common-pair reversal | both labels share one public pair; outer-supremum direction explicit | PASS |

## Diagnostic status

The test suite first failed because the verifier module did not exist. After
implementation it passed seven tests, including three deliberately corrupted
fixtures that must be rejected. High-precision fixtures covered near-zero and
near-saturation variance, zero budgets, branch equality, and large log-domain
dictionary size.

These non-hits are falsifier diagnostics only. The analytic identities and
inequalities above control the result.

## Verdict

No legal strict-interior target-level counterexample, route failure, stronger
assumption, or theorem drift was found.

