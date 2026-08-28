# Four-Budget Minimax Characterization

## Theorem

For the frozen Appendix A.1 expected-absolute-risk experiment, universal
constants `0<c<C<infinity` exist such that, for every integer `n>=1` and
every `(a,s,b,t) in [0,1]^4`,

\[
cL_\star\le m(n,(a,s),(b,t))\le CL_\star,
\]

where

\[
L_\star=q+(a+s^2)(b+t^2)+(s\wedge t)^2
+t(a\wedge t)+s(b\wedge s).
\tag{1}
\]

## Lower direction

The unified lower-envelope theorem proves the first inequality globally. Its
three ingredients constrain the same minimax number and are combined through
a maximum, not by adding unrelated Bayes experiments.

## Upper direction

The nonasymptotic TAME Theorem 3.1 reduction in `ASSUMPTION_AUDIT.md` gives

\[
m\lesssim q+V,
\qquad V=\min\{A,D,T_\mu,T_\pi\}.
\]

The analytic Gate-1 theorem gives `V<=6X`, where

\[
X=AB+M+t(a\wedge t)+s(b\wedge s).
\]

Consequently `m<=C(q+X)=CL_star`. The reverse algebraic comparison also
shows that the current upper envelope cannot be asymptotically smaller than
the new lower formula up to constants.

## Mechanism statement

The two cross interactions are capacity-truncated:

- outcome approximation can interact with propensity learnability only up to
  `t(a wedge t)`;
- propensity approximation can interact with outcome learnability only up to
  `s(b wedge s)`.

When `a>>t`, the first cost is `t^2`, not `at`; when `b>>s`, the second is
`s^2`, not `bs`. The saturation is realized by finite dictionaries whose
log-cardinality is proportional to `Nt^2` or `Ns^2`.

## Status boundary

This file records a K2 theorem package, not a manuscript and not a novelty
claim. Its novelty status is controlled separately by the theorem-level
collision audit.

## Verdict

`GATES 1--3 AND GLOBAL UPPER REDUCTION PASS`.

