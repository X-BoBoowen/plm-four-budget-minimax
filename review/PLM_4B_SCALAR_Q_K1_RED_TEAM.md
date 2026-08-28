> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# PLM-4B Scalar-Q K1 Reviewer-2 Red Team

## Reject-level attacks and dispositions

1. **The old construction already controlled probabilities, so the issue is cosmetic.** Reject. At \(B_0=64,v_0=1,n=1\), the true target is \(4\), outside the model. This is a genuine model-membership defect.
2. **Clipping the estimate to \([-3,3]\) repairs it.** Reject. Estimator post-processing cannot put the data-generating target back into the parameter space.
3. **Adding 3 might break response validity.** Reject. The revised scale is a minimum, so every inherited probability/envelope/distance inequality weakly improves.
4. **The proof uses a decimal evaluation of \(e^{1/32}\).** Reject. The certified chain is \(e^{1/32}<32/31\), derived from the geometric series, giving chi-square \(<1/31<1/16\).
5. **The cap collapses near \(v_-=0\) or \(v_-=B_0^2\).** Reject. The one-sided limits are \(\min\{3,B_0/16\}\) and \(1/16\), both positive.
6. **The three cap branches cannot all be active.** Reject. Exact strict examples are \((64,1)\), \((3,1/4)\), and \((3,4)\) for target, \(B_0/16\), and variance branches.
7. **The K1 splice forgot the K0 \(c_{\rm rad}\) rescaling.** Rejected after explicit audit: P/O/M use \(\lambda_\rho,\lambda_\rho,\lambda_\rho^2\), and \(\lambda_\rho=\min\{1,192c_{\rm rad}/23\}>0\).
8. **Small-\(n\) and equality cells overlap or leave a hole.** Reject. \(n<16\) has priority; for \(n\ge16\), strict budget-below uses scalar and equality/above uses finite. Every cell is assigned once.
9. **All-zero budgets prove the zero-radius manuscript formula.** Reject. K1 claims only exact zero complexity at every positive radius and leaves S-001/M-001 open.
10. **A finite rational sweep proves the theorem.** Reject. The sweep is falsifier evidence only; the continuous-domain result follows from symbolic squared inequalities.
11. **The extra \(B_0/16\) cap is redundant.** Partly correct but nonfatal. It is conservative after adding the target cap, yet retaining it is a surgical correction that preserves every old inequality and only shrinks a fixed constant.
12. **Terminal A would make the candidate proof-complete.** Reject. M-002, M-003, M-004, S-001/M-001, presentation, and novelty/significance remain outside K1; progress stays 82%.

## Area-Chair-level assessment

S-002/RN-001 is locally repairable without a rate or domain change. The strongest remaining objection is not the scalar law but the unresolved global upper/presentation issues. K1 should receive only local proof-asset credit.
