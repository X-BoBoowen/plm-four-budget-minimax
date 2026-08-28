# Independent Hostile Proof Audit

This audit re-derives the witness from the raw four-atom law rather than trusting Appendix C.3 or the forward certificate.

## Raw re-derivation

For fixed \(t\), summing the two sign masses gives one. Their minimum is

\[
\frac12-\frac{|\theta_\omega|\sqrt{v_0}}{B_0}
\ge\frac12-\frac1{16}=\frac7{16}>0.
\]

Thus the conditional law exists. Multiplying by the treatment mass \(1/2\) gives

\[
P_\omega(t,r)=\frac14\left(1+\frac{2r\theta_\omega t}{B_0}\right),
\]

so all four atoms sum to one and are positive. Independently,

\[
\mathbb E[R\mid T=t]
=\left(\frac12+\frac{\theta_\omega t}{B_0}\right)
-\left(\frac12-\frac{\theta_\omega t}{B_0}\right)
=\frac{2\theta_\omega t}{B_0}.
\]

Therefore \(\mathbb E[Y\mid T]=\theta_\omega T\), exactly the PLM regression with zero nuisances. Symmetry of \(T\) gives treatment centering and exact variance \(v_0\).

Target membership is checked before any decision rule:

\[
|\beta_\omega|=\frac{d_\rho^\star}{\sqrt n}\le3.
\]

No target-clipping operation appears in the generative law.

## Independent distance derivation

Against uniform \(Q\), the likelihood perturbation is \(h=2r\delta_nt/B_0\). Direct summation over four atoms gives \(\mathbb E_Qh=0\) and

\[
\mathbb E_Qh^2
=\frac14\sum_{t,r}\frac{4\delta_n^2t^2}{B_0^2}
=\frac{4(d_\rho^\star)^2v_0}{nB_0^2}.
\]

The variance cap makes this at most \(1/(64n)\). Tensorization produces \((1+K_q)^{2n}-1\); the rational exponential bound gives \(<1/31\), and the triangle-through-\(Q\) bound gives cross TV \(<3/16\). Applying the expected-\(L_1\) testing inequality with separation \(2d_\rho^\star/\sqrt n\) yields the conservative constant \(3d_\rho^\star/8\).

This derivation uses neither the exact checker nor a numerical approximation.

## Assumption-use map

| Assumption | First place used | Not used to hide |
|---|---|---|
| \(B_0\ge3\) | converts target cap \(|\beta|\le3\) into the global \(B_0\) target envelope | response probabilities or TV |
| \(v_->0\) | nondegenerate treatment variance and strict positivity of every cap term | a uniform-in-\(\rho\) constant |
| \(v_-<B_0^2\) | \(|T|=|u|<B_0\) and interior classification | saturation equality |
| \(v_-\le v_+\) | places exact \(v_0=v_-\) inside the variance interval | changing the variance |
| \(c_{\rm rad}>0\) | accepted K0 domain and \(\lambda_\rho>0\) | scalar likelihood calculations |
| \(n\ge1\) integer | target and probability bounds are worst at \(n=1\); total sample is \(2n\) | an asymptotic-only argument |
| Budgets in \([0,1]\) | \(P,O,M,ab\le1\) on the \(n<16\) splice | the raw scalar law |

No lower bound on \(v_-\) beyond strict positivity, no upper bound away from \(B_0^2\), no lower bound on \(c_{\rm rad}\) beyond positivity, and no restriction on \(n\) beyond \(n\ge1\) has been introduced.

## Reviewer-2 boundary attacks

1. **Target equality at \(n=1\):** legal because the target interval is closed.
2. **Minimum envelope \(B_0=3\):** the target remains bounded and one inherited/variance cap is positive.
3. **Near-zero variance:** the variance cap loosens; the remaining two caps stay positive.
4. **Near-saturation variance:** the variance cap tends to \(1/16\), and treatment magnitude remains strictly below \(B_0\).
5. **Likelihood-ratio sign:** \(|h|\le1/8\), so both \(1+h\) and \(1-h\) stay at least \(7/8\).
6. **Large \(n\):** target separation has the intended root-\(n\) order while \(2nK_q\le1/32\).
7. **Tiny positive \(c_{\rm rad}\):** K0 gives \(\lambda_\rho>0\); P/O/M finite constants may shrink but remain fixed-\(\rho\) positive.
8. **Zero budgets:** component terms vanish and the scalar singleton has zero complexity at every positive radius; the separate literal-\(r=0\) syntax remains open.
9. **Equality splice:** \(n=16\) and equality in the component budget are assigned once to the finite branch.
10. **Different public pairs in assembly:** the existing outer supremum supports a maximum of separate valid component lowers; K1 does not add Bayes risks.

No attack creates an S-002/RN-001 counterexample.

## Most likely residual failure location

If the revised witness were nevertheless wrong, the most plausible location among the requested choices would be the **splice constant**, not target range, response envelope, or likelihood distance. The raw-law checks are single-line consequences of distinct cap branches, whereas the splice consumes separate historical P/O/M/\(ab\) certificates and the accepted K0 \(\lambda_\rho\) factors. K1 therefore explicitly carried \(\lambda_\rho,\lambda_\rho,\lambda_\rho^2\) into P/O/M and rechecked equality and small-\(n\) branches. The zero-radius presentation issue is still independently registered and is not disguised as an S-002 failure.

## Hostile verdict

The corrected scalar law survives independent re-derivation. The only fixed-constant change is \(d_\rho\mapsto d_\rho^\star\). The root-\(n\) rate, full stated interior \(\rho\) domain, and all-\(n\) splice order survive.
