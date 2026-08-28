# Quantifier Audit

## Exact order

The source order is

\[
\sup_{F_\mu,F_\pi}\ \inf_{\widehat\beta\text{ tailored to public classes}}\
\sup_{P\in\mathcal P(F_\mu,F_\pi)} E|\widehat\beta-\beta(P)|.
\]

The proof respects this order as follows.

1. **Outer class choice.** For each `n`, select one explicit common finite class pair. This pair is proved admissible before the distribution prior is used.
2. **Class-tailored estimator.** After that choice, the estimator may know `rho,alpha,p`, every Walsh function, all four `F/G` descriptions, and all four budgets. The proof restricts neither its computation nor its use of the class.
3. **Distribution supremum.** Both finite priors are supported within the same `P(F_mu,F_pi)`. The latent `(J,Sigma)` is merely the adversarial component label, not hidden information that the source promised to reveal.
4. **Bayes insertion.** For every estimator, the component supremum dominates the equal-weight average. The testing inequality is therefore pointwise before the estimator infimum.
5. **Infimum.** Since the same lower bound holds for every estimator, it survives the infimum.
6. **Outer supremum.** The supremum over all admissible class pairs is at least the value at the frozen pair.

## Potential source ambiguity: witnessing `G`

`H_n` asserts existence of a black-box class `G`, while Appendix A.1 says the estimator may use potential black-box classes tailored to `F`. The frozen witness supplies explicit `G_mu,G_pi` and grants them to the estimator. Granting this information can only make the lower bound harder; no ambiguity is exploited.

## `n`-dependent classes

The object itself is `m(n,...)`, and both `H_n` and its stochastic condition depend on `n`. No outer quantifier requires one fixed class across all sample sizes. The theorem thus supplies a sequence of finite class pairs, one for each `n`, with fixed covariate dimension and growing resolution.

## Zero budget

The source simultaneously permits budgets in `[0,1]^2` and discusses the zero-stochastic boundary. P1 uses the only coherent continuous-extension interpretation at `r=0`. If a reader insists on treating the printed `0/0` as undefined, then the source minimax quantity at the requested face is itself undefined; that is a notation defect in the controlling problem, not a counterexample to the finite lower-bound construction. The theorem statement discloses the convention.

## Verdict

No quantifier reversal, common-class mismatch, latent-class ignorance, or computational restriction is used.
