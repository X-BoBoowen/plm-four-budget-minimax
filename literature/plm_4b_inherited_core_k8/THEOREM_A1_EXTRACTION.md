# Theorem A.1 Source-Exact Extraction

Primary locator: arXiv:2606.06368v1, Appendix A.1, PDF pp. 19--20 in the
source's numbering; `append.tex` lines 12--38; experimental HTML lines
487--502.

## Exact fields

| Field | Source-exact audit |
|---|---|
| Minimax quantity | `m(n,delta_mu,delta_pi)=sup_{F_mu in H_n(delta_mu), F_pi in H_n(delta_pi)} inf_{hat theta} sup_{P in P(F_mu,F_pi)} E_{P^{2n}} |hat theta-theta(P)|` |
| Quantifier order | outer public class-pair supremum, then class-tailored estimator infimum, then law supremum |
| Sample size | `2n` i.i.d. tuples; stochastic budgets use `n` |
| Loss | expected absolute coefficient error |
| Covariate | `X~nu_d`, where the paper uses uniform measure on `[0,1]^d` |
| PLM | `T=pi(X)+u`, `E[u|X]=0`; `Y=T beta+mu(X)+epsilon`, `E[epsilon|X,T]=0` |
| Boundedness | `|beta| vee |v| <=3`, `|T| vee |Y|<=3`; nuisance and black-box classes lie in the sup-norm-3 set `T` |
| Treatment residual variance | `E[u^2|X] identically v>=1/3`; theorem statement does not fix one v across hard labels |
| Approximation budget | `sup_{f in F} inf_{g in G} ||g-f||_2 <= delta^appr` |
| Stochastic budget | `sup_{r>=delta^stoc} R_{n,nu_d}(r; partial G)/(3r) <= delta^stoc` |
| Budget domain | each `(delta^appr,delta^stoc)` belongs to `[0,1]^2` |
| Upper formula | `q + [a+s^2] wedge [(a+s)(b+t)]` |
| Lower formula | `q + (a+s^2)(b+t^2) + (s wedge t)^2` |
| Constants | comparison constants depend on the paper's fixed boundedness/lower-bound constant; not on n or budgets |
| n-scope | the notation defines `lesssim/gtrsim` through inequalities for `n>=C`; the source does not state an all-n hard-family closure |
| Hard-class description | one sentence: L-infinity balls of radius delta and sparse linear models |
| Proof locator | claimed supplement; absent from every public S1 artifact audited in K8 |

## Exact summand decomposition

\[
q+(a+s^2)(b+t^2)+(s\wedge t)^2
=q+ab+at^2+bs^2+s^2t^2+M.
\]

| Source summand | Needed after K6/K7? | Dominating certified term | Source proof locator | Hard pair exposed? |
|---|---:|---|---|---:|
| `q` | No | K6 native `q` | absent supplement | no in A.1 |
| `ab` | Yes | None | absent supplement | no |
| `at^2` | No | O | absent supplement | no |
| `bs^2` | No | P | absent supplement | no |
| `s^2t^2` | No | M | absent supplement | no |
| `M=(s wedge t)^2` | Yes | None | absent supplement | no |

The source statement is accurately extracted. Accuracy of the statement does
not establish the missing submodel/hard-pair transfers.

