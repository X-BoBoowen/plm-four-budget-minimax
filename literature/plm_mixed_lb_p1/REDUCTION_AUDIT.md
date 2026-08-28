# PLM-MIXED-LB-P1 Executable Reduction Audit

## Reduction criterion

A prior theorem directly or routinely implies P1 only if an auditor can list
the substitutions and standard inequalities that produce the frozen theorem
without proving a new structural membership, identifiability, or access
lemma. Merely sharing a product-rate formula or a fuzzy prior is insufficient.

## R1 — Controlling Appendix A.1 theorem

**Attempted reduction.** Substitute `(a,s;b,t)=(rho,0;0,rho)` in Gu--Yin--
Cai--Fan Theorem A.1.

**Executable output.** The upper becomes `O(q+rho^2)`. The lower becomes the
source lower expression, of order `q+rho^3` on the Core sequence, not
`q+rho^2`.

**Verdict.** No collision. The source defines the exact object and supplies
the matching upper, but not P1's lower.

## R2 — TAME shared-class lower

**Attempted reduction.** Use a shared signed-Walsh sparse class in Proposition
2.3 with stochastic radius `rho` and choose one approximation error to be
zero.

**Failure.** The theorem's shared class/radius applies to both nuisance sides.
The public outcome coordinate in P1 is exactly zero-stochastic through a
singleton learner, whereas the rich Walsh class is on the propensity side.
Using the rich class for both sides does not certify `F_mu in H_n(rho,0)`.
Setting the shared stochastic radius to zero removes the propensity
complexity that generates the product.

**New lemma needed.** A two-class asymmetric version with independent
stochastic radii. That is essentially the missing theorem, not a routine
substitution.

**Verdict.** No direct or routine lower reduction.

## R3 — Jin--Syrgkanis Theorem 6.1

**Attempted reduction.** Set both anchored `L2` radii to the relevant total
errors and use its product-radius fuzzy lower.

**Failure.** The anchored centers are part of the distributional experiment.
P1 instead exposes class descriptions and allows the estimator to learn from
them; the budgets constrain approximation and localized empirical complexity
of whole classes. An anchored ball neither gives the `H_n` membership nor
simulates this extra learner access.

**New lemma needed.** A deficiency/reduction or explicit class realization
showing that the anchored hard subexperiment remains hard after the public
class and training access is added, together with separate `H_n` certificates.
P1 supplies this by a new finite construction, not by invoking Theorem 6.1.

**Verdict.** Nontrivial transplantation, not a routine corollary.

## R4 — Jin--Syrgkanis Theorem 7.5

**Attempted reduction.** Under constant residual variance, translate the ECC
numerator into a coefficient and substitute product radii.

**Failure.** Even if the target translation is made, the theorem remains a
quantile lower over anchored nuisance neighborhoods. Expected absolute loss
can be related to a fixed-probability separation by a standard step, but that
does not solve the public-class/critical-radius or outer-quantifier mismatch.

**Verdict.** Target translation plus a material interface lemma is required;
not direct.

## R5 — Jin--Mackey--Syrgkanis Theorem 3.1

**Attempted reduction.** Use the binary-treatment PLM coefficient theorem
with outcome and propensity errors of order `rho`.

**Failure.** The theorem conditions on fixed nuisance estimates and anchored
`L2` discrepancies. In P1, no fitted nuisance is handed to the learner; the
learner receives and may refit public finite classes. The desired outcome
budget has stochastic coordinate exactly zero while the propensity budget has
approximation coordinate exactly zero. No parameter substitution constructs
those classes or proves the uniform localized difference-class bound.

**Routine pieces.** Threshold tests can convert quantile separation to an
absolute-risk constant; binary-treatment encoding is compatible.

**Nonroutine missing piece.** One finite experiment must jointly (i) survive
the stronger public-class learner access, (ii) realize the separate `H_n`
coordinates, and (iii) retain mixture closeness. This is P1's central proof
obligation.

**Verdict.** Closest mechanism ancestor; not a direct or routine theorem
corollary.

## R6 — BKW fuzzy-hypothesis results

**Attempted reduction.** Reuse the fuzzy priors and product-rate conclusion.

**Failure.** The results concern anchored pilots and quadratic/ECC
functionals under squared risk. A target/model substitution, a loss
translation, and the full public-class bridge are all required.

**Verdict.** Method lineage only.

## Interface-materiality test

The missing bridge is material rather than cosmetic for three falsifiable
reasons:

1. granting a learner a public class can make an anchored hard family easy;
   hardness is not monotone in the required direction without an explicit
   experiment;
2. the zero stochastic-radius outcome boundary rules out simply using one
   shared rich class;
3. the source definition controls the entire difference class and every
   localization `r>=rho`, not only the norms of the latent functions.

P1's budget-membership proof and finite-mixture proof discharge these duties
for the frozen family. They do not establish a general anchored-to-`H_n`
reduction.

## Reduction verdict

`NO EXECUTABLE DIRECT OR ROUTINE REDUCTION FOUND`.

This verdict is supported by failed field-level reductions, not by search
non-hits. The proof mechanism remains substantially inherited, so the verdict
does not assert novelty or priority.

