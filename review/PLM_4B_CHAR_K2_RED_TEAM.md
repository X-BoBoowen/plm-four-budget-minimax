> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# PLM-4B-CHAR-K2 Independent Red Team

## Reviewer 1 — Minimax and probability proof

### Main attack

The two priors could be close only because the construction forgets that the
learner sees the public class, or because the two labels live in different
class pairs.

### Findings

- Both labels and all latent components in each orientation lie in one fixed,
  public class pair.
- Public knowledge reveals the dictionary but not the coordinate/sign drawn
  once for all `2n` samples; the exact mixture averages over that remaining
  uncertainty.
- Each rich class is checked through its *complete pairwise difference
  class*, not an anchored subset.
- The two labels share an exact `TY` channel, and the full mixture second
  moment is derived both by a likelihood-ratio kernel and by a raw-mass Gram
  matrix.
- The outer-supremum quantifier is used correctly; the three lower bounds are
  combined through a maximum.

### Remaining objection

The proof is tailored to binary `T,Y` and Walsh classes. This limits method
novelty but not theorem validity, because these are legal adversarial
subclasses of the source model.

### Verdict

`ACCEPT THE TWO LOWER THEOREMS`.

## Reviewer 2 — Algebra and upper-envelope adversary

### Main attack

Corollary 3.2 has a consistency assumption and an `o(q)` remainder. Citing it
globally would invalidate the characterization.

### Findings

- The source reconstruction discloses this mismatch and does not use the
  corollary globally.
- The global reduction starts from nonasymptotic TAME Theorem 3.1, maps every
  source assumption, repairs only the reference critical-radius display
  threshold, integrates the exponential tail, and clips the estimate.
- A fixed-threshold partition covers large stochastic budgets: constant-risk
  cells are absorbed by `M`, `O`, or `P`; the remaining imbalanced cells use
  the small-reference branch with explicit inequalities
  `T_pi<=AB+3P+2M` or `T_mu<=AB+3O+2M`.
- The algebra theorem itself is analytic over six exhaustive regimes and
  includes all zero faces. The rational grid is not used as proof.

### Remaining objection

The formalization phase should expand the standard localized-ERM statement
and tail-integration calculation into standalone lemmas, since these steps
are presently reductions to primary theorems rather than re-proved from
first principles. This is a presentation obligation, not a missing
independent breakthrough.

### Verdict

`ACCEPT GLOBAL MATCHING SUBJECT TO FORMAL WRITE-UP OF THE SOURCE REDUCTION`.

## Reviewer 3 — Novelty, mechanism, and significance

### Main attack

K2 may be P1 plus its mirror, with rate algebra attached; alternatively the
formula may be a routine corollary of anchored product-radius lower bounds.

### Findings

- O generalizes P1 from one sequence to all `a,t` and identifies why the
  product saturates at `t^2`.
- P is not a formal mirror: its treatment amplitude must be contracted, its
  residual variance changes by label, and its two channel kernels differ.
- Anchored prior work supplies the fuzzy/product mechanism but not public
  class access, separate localized budgets, or the four-budget outer
  quantifier. Executable reductions fail at those fields.
- The full contribution is a matching phase law, not two isolated faces:
  algebra, global lower, nonasymptotic upper reduction, and positive
  thickening form one coherent stack.

### Remaining objection

The proof architecture is inherited and the upper algorithm is entirely
TAME. Any paper must lead with the new minimax law and capacity-truncation
principle, not claim a new estimation or fuzzy-hypothesis method. Given the
recency of the controlling papers, forward-citation risk is unusually high.

### Verdict

`MATERIAL THEOREM SIGNAL; NO PRIORITY CLAIM`.

## Cross-review synthesis

The strongest rejection route was the global-upper assumption mismatch. It
is answered only by the explicit Theorem-3.1 reduction and fixed-threshold
partition; Corollary 3.2 by itself remains insufficient. No reviewer found a
fatal error in the two lower constructions, algebraic equivalence, minimax
combination, or positive-thickening result. No direct/routine theorem
collision survived field-level reduction.

The package clears the K2 terminal-A bar and merits formal Idea/Program
formalization. It does not authorize a manuscript, “first” claim, new
estimator claim, or experiment.

