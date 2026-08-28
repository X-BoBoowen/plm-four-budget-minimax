# Initial Approximate-ERM Lemma

## Conditional analytic statement

Fix one public witness class `G` whose difference class is pointwise
measurable, and suppose a Borel `tau`-approximate empirical risk minimizer is
available. Under the Appendix bounded PLM law and

\[
\sup_{r\ge s}\frac{R_n(r;\partial G)}{3r}\le s,
\]

there are universal constants `C,c>0` such that, for every confidence
parameter `z>=1`,

\[
\|\widehat\pi-\pi_0\|_2
\le C\{b+s+\sqrt{z/n}+\sqrt\tau\},
\tag{E1}
\]

for the treatment ERM, and

\[
|\widehat\beta-\beta_0|+\|\widehat\mu-\mu_0\|_2
\le C\{a+s+\sqrt{z/n}+\sqrt\tau\},
\tag{E2}
\]

for the joint PLM ERM, with failure probability bounded by a universal
multiple of `exp(-c z)` plus the localized-process tail.

The letter `s` in (E1) is the stochastic budget of the corresponding class;
for the propensity application it is `t`.

## Independent proof

1. Choose a comparator in `G` within an arbitrarily small amount of the
   declared approximation radius. The approximate basic inequality bounds
   the empirical excess square loss by the comparator misspecification term
   plus `tau`.
2. For the treatment fit, expand with
   `T=pi0(X)+u`. The multiplier term indexed by `partial G` has conditional
   mean zero. Symmetrization, contraction, and dyadic localization give on
   each shell
   `|(P_n-P)u h| <= C{(s+sqrt(z/n))||h||_2+(s+sqrt(z/n))^2}`.
3. The quadratic empirical process on the same difference class is controlled
   by the identical localization. Absorb the linear radius term with
   `2uv<=u^2+v^2` to obtain (E1).
4. For the joint fit write the prediction difference as
   `d_beta T+h(X)`. Conditional residual variance gives population curvature:

   \[
   E(d_\beta T+h)^2
   =E(d_\beta u)^2+E(d_\beta\pi_0+h)^2
   \ge c_0\{d_\beta^2+\|h\|_2^2\},
   \]

   where the second comparison uses bounded `pi0`. The scalar `d_beta T`
   adds only a one-dimensional `sqrt(z/n)` process. The same absorption yields
   (E2).
5. Objective tolerance contributes `sqrt(tau)`. With `tau=n^-8`, it is
   negligible relative to `q`.

No convexity, closedness, or star-shapedness is used in the basic inequality;
the uniform shell bound uses exactly the all-radii Appendix condition.

## Required uses

- In an O cell with `y=b+t>=K_edge h_n`, choose
  `z` proportional to `n y^2`. Then (E1) gives
  `||hat_pi-pi0||<=K_fit y` with polynomially small failure, without an
  additive `h_n` inside the linear `a delta_pi` term.
- The same-side outcome error may be bounded by `C(x+h_n)` because it is
  squared in Theorem 3.1.
- The R use is analogous with confidence proportional to `n x^2`.

## Exact-quantifier verdict

The analytic inequality is valid under a conventional measurable-class/ERM
interface. Appendix A.1 does not supply that interface for every admissible
class. Therefore (E1)--(E2) are not a complete global estimator-existence
lemma under the literal native quantifiers.

This unresolved selector issue is independent of the branch counterexample:
the counterexample uses finite singleton classes, so all its ERMs are exact
and measurable.

