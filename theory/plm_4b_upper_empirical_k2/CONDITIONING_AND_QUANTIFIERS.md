# Conditioning and quantifier audit

## 1. Sigma-fields

Use the frozen split notation
\[
 \mathcal F_2=\sigma(\mathcal D_2),\qquad
 \mathcal F_X=\mathcal F_2\vee\sigma(X_{1:n}),\qquad
 \mathcal F_T=\mathcal F_X\vee\sigma(T_{1:n}).
\]

| Random object or inequality | Measurable/fixed under | Remaining centered randomness |
|---|---|---|
| \(\widehat\pi,\widehat\beta_0,\widehat\mu\) | \(\mathcal F_2\) | all of D1 |
| O edit \(\widehat a\) | \(\mathcal F_T\) | D1 outcome noise \(\varepsilon_i\) |
| \(P_1\{\varepsilon(\widehat a-w)\}\) | weights fixed under \(\mathcal F_T\) | independent centered \(\varepsilon_i\) |
| \((\mu_0-g_\mu)w\) | comparator fixed; condition on D1 \(X\) | centered \(u_i\) |
| R edit \(\widehat m\) | \(\mathcal F_X\) | D1 treatment and outcome |
| \(P_1(r_mu)\) | \(r_m\) fixed under \(\mathcal F_X\) | centered \(u_i\) |
| \(P_1\{\varepsilon(u-e_\pi)\}\) | weights fixed under \(\mathcal F_T\) | centered \(\varepsilon_i\) |

The O edit uses D2 fits and D1 \((X,T)\), but not D1 \(Y\). The R edit uses
D2 outcomes and D1 \(X\), but not D1 \(T,Y\). Thus the fitted weighted
inequalities use exactly the conditional independence left by the sample
split.

## 2. Uniform-event order

For each fixed \(z\), every public-class and joint-class empirical-process
event is constructed uniformly over its supplied countable core. Only after
intersection of this finite collection of events are
\(\widehat\mu-g_\mu\), \(\widehat\pi-g_\pi\), \(\widehat a\), and
\(\widehat m\) substituted. No pointwise bound is evaluated at a random
index.

The event \(\mathcal E_z\) may be different for each \(z\). Tail integration
uses only the scalar statement
\[
  \Pr\{L>A(z)\}\le C_\rho e^{-z}
\]
for each deterministic \(z\); it never requires
\(\cap_z\mathcal E_z\).

## 3. Representation and optimization

The joint empirical minimization uses rational \(\beta\) and the supplied
represented public class. Rational population comparison plus
\(\eta\downarrow0\) handles irrational truth. Calibration suprema are uniform
before represented fitted differences are inserted. These observations
support K2's proof steps but do not purport to close the separately frozen
general M-004 presentation issue.

## 4. Minimax order

The correct order is:

1. fix the public theorem tuple \(\Gamma\);
2. use the single public estimator prescribed for that \(\Gamma\);
3. for each \(P\in\mathcal P(\Gamma)\), prove the probability and expectation
   inequalities with constants depending only on fixed \(\rho\);
4. take \(\sup_{P\in\mathcal P(\Gamma)}\);
5. use the deterministic P/O/M selector and fallback assembly;
6. only then take the stated outer supremum over legal \(\Gamma\).

No \(P\)-dependent learner, no exchange of infimum and supremum, and no
population oracle appears. Comparator functions are proof witnesses chosen
after fixing \(P\), which is legal because they never enter the algorithm.

## 5. Q1/all-\(n\) lift

The O/R inequalities apply on their safe large-budget cells. The already
certified scalar witness handles the frozen small-\(n\)/small-budget splice,
and the existing deterministic fallback handles unsafe cells. K2 changes
neither cell assignment nor equality convention. Maximum-to-sum assembly
uses only nonnegative component risks and fixed-\(\rho\) constants, so the
corrected O/R constants do not change the headline rate.

