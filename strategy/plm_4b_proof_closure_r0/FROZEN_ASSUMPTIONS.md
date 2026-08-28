# Frozen Candidate-C0 Assumptions

Status: `FROZEN — NO STRENGTHENING AUTHORIZED`.

Freeze time: `2026-08-23T14:37:46.2308840+08:00`.

- Two independent iid halves of size `n`, with `n>=1`.
- `T=pi_0(X)+u`, `Y=beta_0 T+mu_0(X)+epsilon`.
- `E[u|X]=0`, `E[epsilon|X,T]=0`, and
  `E[u^2|X]=v` for a law-specific constant `v in [v_-,v_+]`.
- The fixed envelope `B_0>=3` bounds all variables, truths, residuals, target,
  and public-class evaluations where used.
- The learner receives the two public class representations, budgets
  `(a,s,b,t) in [0,1]^4`, `n`, and the fixed regularity tuple before data.
- Population-L2 approximation upper bounds are `a` and `b`.
- The only stochastic assumptions are the displayed all-radii localized
  Rademacher bounds for `diff(G_mu)` and `diff(G_pi)` under `P_X`.
- Each public class has its own fixed countable pointwise-dense enumeration;
  evaluation is measurable for the observation and discrete within-class
  index.  Dominated convergence preserves population and empirical infima.
- Approximate minimization tolerance is `tau_n=n^-12`; scalar coefficients use
  rational enumeration.  No attainment is assumed.
- Expected absolute target error is the loss; estimators may be improper and
  information-theoretic but must be Borel on the selected decision space.
- Constants may depend only on `(B_0,v_-,v_+,c_rad)`.

Not assumed: convexity, star-shapedness, entropy integrals beyond the two
all-radii budgets, compactness, analytic optimizer graphs, a universal class-
code space, joint Borel evaluation across arbitrary class representations,
known truths/approximants/realized errors, efficient optimization, or unknown-
budget adaptation.

