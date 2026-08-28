# Frozen Estimator: Definition and Well-Definedness Audit

## Definition

The controlling definition is exactly the estimator frozen in
`strategy/plm_4b_upper_r1/FROZEN_UPPER_THEOREM.md`:

1. second-split `n^-8`-approximate joint outcome/coefficient ERM and treatment
   ERM;
2. four candidates A, D, O, and R;
3. deterministic scores `A`, `D`, `T_mu`, `T_pi`, with O/R eligibility fixed
   before the audit;
4. first minimizer in the fixed order A,D,O,R;
5. zero for the fixed small-`n` branch and final scalar clipping to `[-3,3]`.

No realized fit error, denominator, or candidate output enters the selection.

## Exact-argmin repair

Replacing an exact empirical minimizer by an objective-value
`tau_n=n^-8` approximate minimizer would remove nonattainment for any *fixed*
data set whenever the infimum is finite. The induced excess prediction radius
is at most order `sqrt(tau_n)=n^-4`, hence is absorbable by `q`.

This numerical observation is not yet a measurable-selector theorem.
Appendix A.1 quantifies over arbitrary classes satisfying a Rademacher
inequality; it does not assume a standard-Borel parameterization, pointwise
measurability, a countable dense subclass, or a supplied ERM algorithm. For an
arbitrary set-valued class description, existence of a pointwise approximate
minimizer does not imply that it can be chosen Borel measurably as data vary.
The current source formulations use `argmin` and do not close this gap.

## Weight-program existence

For O, the source says to set the weights to zero if the objective admits no
finite minimizer. That fallback is not compatible with the stated oracle
bound unless nonexistence is shown to lie outside selected cells. The R
algorithm gives an argmin but no analogous fallback. A positive quadratic
penalty makes the finite-dimensional objective coercive only after the
adversarial supremum is known to be finite and lower semicontinuous. Those
properties are proved in the one-class proof on a high-probability event, not
for every arbitrary reference-class description at the algorithm-definition
level.

## Branch-level fatal result

Even granting measurable singleton ERMs and finite weight programs, the
frozen estimator fails. `BRANCH_SELECTION_LEMMA.md` gives a rational singleton
class pair for which D is the unique budget-score minimizer, the frozen
truncated D estimator is identically zero, the true coefficient is one, and
`L_star` tends to zero.

Therefore the estimator-level verdict is

`NOT A VALID GLOBAL UPPER ESTIMATOR UNDER THE FROZEN BRANCH RULE`.

This does not refute the existence of another class-aware estimator or the
mathematical truth of the four-budget characterization. It refutes this R1
reduction and blocks theorem promotion.

## Additional frozen-constant mismatch

The frozen A procedure set `M=18`, corresponding to `2*3^2`. Appendix A.1
bounds `T,Y,beta,mu,pi` by three, but this only implies
`|u|<=6` and `|epsilon|<=15`. Applying the source SADE Condition 2.1 and
Theorem 2.1 uniformly therefore requires taking the regularity constant at
least `15` and the displayed sufficient truncation at least `2*15^2=450`.
The frozen `M=18` is not certified by the source theorem. This is a second
estimator-level failure; it is not used to manufacture the D counterexample.
