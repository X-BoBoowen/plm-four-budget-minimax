> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# DIMSEL-K0 adversarial Reviewer-2 report

## Mathematical attacks

1. **“The four-atom reduction reverses the ratio.”**  Rejected: the reduced
   selector has fewer legal triples, so its numerator weakly rises, while its
   variance weakly falls; the reduced ratio is the larger one needed for an
   upper reduction.
2. **“CD4 controls only a trace.”**  Rejected: every chart proves an entrywise
   matrix equality `E A_Q=M/5`, strictly stronger than a scalar trace check.
3. **“The law is biased, so `M` is the wrong covariance.”**  Rejected: the
   left side is explicitly target-centred second moment, including bias
   square.  No covariance substitution occurs.
4. **“The atlas is only a rational grid.”**  Rejected: the three symbolic
   inequalities partition the full ordered simplex and the six moment
   identities are polynomial equalities.  The grid is only regression QA.
5. **“Faces select absent categories.”**  Rejected: every zero-mass category
   is deleted; smaller active supports use their own legal count grids.
6. **“Sharpness is planar.”**  Rejected: the asymmetric equality witness has
   four positive unequal masses and a positive-definite rational Gram, with
   all 20 exact losses.
7. **“Caratheodory says four counts.”**  Rejected: `Sym_3` has dimension six,
   and the 20 moment matrices have exact affine dimension six at uniform
   mass.  Seven is the safe general support bound.

## Scientific attacks

### Is this just another table cell?

No in the narrow terminal sense: the arbitrary-`d,n` dominant certificate and
the category-splitting lemma are reusable mathematical operations, and the
four-category proof covers all geometries simultaneously.  The result is
therefore a legitimate dimension-stability signal rather than an isolated
numerical value.

### Does it explain dimension dependence?

Partially.  Splitting explains how an added category contributes exactly the
needed covariance increment when a marginal identity holds.  It does not
show that this identity can be maintained throughout all `d<=n`, nor locate
the high-dimensional transition.

### What is the ML design principle?

Instead of nearest deterministic rounding or enforcing unbiasedness, design
a small law over equal-weight empirical measures whose target-centred moment
matches the source categorical covariance.  For explicit four-atom input,
sort masses, instantiate at most seven counts, and select the count with the
smallest observed geometric loss.  The source support reduction extends this
existence principle to arbitrary finite input.

### Is the selector executable?

At the reduced four-atom level, yes: the chart and weights are closed form and
at most seven losses are evaluated.  A complete end-to-end complexity theorem
for constructing the source reduction is not part of this round and should
not be advertised.

### Does `F(3,3)` alone clear an ICLR paper bar?

No.  The strongest reject-level objection is that one exact cell plus partial
mechanisms does not yet deliver the general dimension law, a sharp dimension
transition, or a separately audited novelty/consequence stack.  Mathematical
correctness and source relevance are insufficient for a paper.

### What single main theorem is missing?

Either a general certificate proving `F(d,n)=2n/(2n-1)` throughout a
nontrivial `d<=n` regime, or a matching boundary theorem identifying exactly
when iterative category splitting succeeds and where the constant changes.
That would unify PLANARSEL's exact low-dimensional assets with DIMSEL's first
diagonal cell without reopening the closed H2 route.

## Reviewer-2 verdict

**Accept Terminal A as an exact, reusable pre-Idea signal; reject any current
Idea/paper promotion.**  No direct theorem collision was located, but novelty
remains unaudited.  The paper floor is not cleared, and no DIMSEL-K1 should
start without a separate PI investment decision.

