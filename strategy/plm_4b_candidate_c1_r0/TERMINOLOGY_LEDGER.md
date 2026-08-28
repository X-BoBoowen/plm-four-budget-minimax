# Terminology ledger

| Canonical form | Definition / use | Forbidden or disfavored variants |
|---|---|---|
| bounded partially linear model (PLM) | authoritative scalar Q1/M1 model | partial linear model, generic semiparametric model when scope matters |
| public class pair \(\Gamma\) | two public nuisance classes and their known representations/budgets | oracle pair, hidden learner |
| M1 representation | known countable pointwise-dense Borel representation | arbitrary unrepresented class |
| paired minimax risk \(R^{\rm pair}_{n,\rho}\) | \(\sup_\Gamma\inf_{\delta_\Gamma}\sup_P\) expected-L1 risk from \(2n\) samples | universal risk, computational risk |
| approximation budgets \(a,b\) | public deterministic approximation radii for outcome/propensity nuisances | bias without definition |
| stochastic budgets \(s,t\) | public stochastic learner radii for outcome/propensity nuisances | variance without definition |
| \(q=n^{-1/2}\) | parametric sampling term | root-n noise when ambiguous |
| \(A=a+s^2\), \(B=b+t^2\) | effective one-direction error envelopes | unexpanded products when comparing rays |
| \(M=(s\wedge t)^2\) | common-stochastic interaction | novel stochastic term |
| \(O=t(a\wedge t)\) | outcome-approximation/treatment-stochastic directional interaction | cross term without direction |
| \(P=s(b\wedge s)\) | propensity-approximation/outcome-stochastic directional interaction | symmetric copy of O |
| strict-interior stratum I | \(0<v_-<B_0^2\) | regular case without definition |
| saturation stratum S | \(v_-=B_0^2\) | limit of I, uniform phase transition |
| empty stratum E | \(v_->B_0^2\) | zero-risk regime |
| variance slack | positive gap \(B_0^2-v_-\) enabling native hard perturbations | overlap alone |
| envelope saturation | equality of residual variance lower bound and squared envelope | generic zero-noise limit |
| directional necessity | separate minimax lower witnesses for O and P | algebraic addition |
| information-theoretic selector | public Borel rule; no efficiency claim | algorithm when polynomial time is implied |

Use `show` only for proved statements, `indicate` for analytic illustrations, and `suggest` for bounded interpretation. Do not use `first`, `unprecedented`, `novel estimator`, `no prior work`, or unqualified `complete theory`.

