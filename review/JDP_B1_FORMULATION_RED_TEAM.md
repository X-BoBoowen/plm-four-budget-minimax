> **PUBLIC SANITIZED DERIVATIVE:** Private path and identity values were replaced for publication.

> **AI-assisted internal review record; not independent human peer review; zero human-review and acceptance credit.**

# JDP-B1-FORMULATION-A0 Adversarial Review

Verdict basis: three independent reviewer lenses followed by a cross-review
synthesis. This is a formulation audit, not an author rebuttal.

## Reviewer 1 — Source and quantifier auditor

### Recommendation

`REJECT BOTH FORKS AT SOURCE TYPING`.

### Major concerns

1. **The official minimax problem is incomplete.** Azize--Basu do not bound
   the action vectors or parameter. A one-round two-action construction makes
   the literal minimax regret infinite. Quoting their normalized rate summary
   does not reconstruct the missing quantifiers.
2. **The frozen privacy interface is wrong.** The protocol says all actions
   except `a_t`; Azize Def. 2 and Shariff Def. 1 say only actions after `t`.
   Past actions are not automatically harmless in the joint distribution for
   an arbitrary causal algorithm with shared randomness.
3. **The adversary is not uniquely typed.** A fixed full dataset is compatible
   with an exogenous sequence, whereas an action-adaptive context generator
   requires a causal neighboring-strategy definition not given in the source.
4. **Reward sensitivity is missing.** Sub-Gaussian does not mean bounded.
   Shariff's mechanism uses a bounded realized row. An upper theorem cannot
   silently inherit that assumption.

### Minor concern

The official expectation convention is also incomplete: the JDP probability
is policy-only while the regret display does not state its probability space.

### Acceptance condition

A new PI-authorized model-specification phase would have to choose the missing
scales, reward treatment, output definition, adversary and privacy ranges
before any theorem card. The current phase forbids that repair.

## Reviewer 2 — Differential-privacy proof-dependency auditor

### Recommendation

`REJECT FU; DO NOT ADVANCE FL`.

### FU objections

1. `L_U` is a framework label, not one lemma. It contains a private mechanism
   for unbounded records, its utility theorem, arbitrary-design simultaneous
   confidence, a cumulative-width theorem, pure-DP handling and a polynomial
   implementation.
2. Chen's information-weighted estimator is distributional. Its expectation
   and conditioning are over i.i.d. contexts. Sarmasarkar's adversarial
   confidence proof is tied to different private matrices, switching events
   and optimizer errors. There is no published-exact plug-in edge.
3. Tree aggregation is not merely a logarithmic bookkeeping device here: its
   operator perturbation enters confidence every round. Removing the positive
   power of `T` is the missing mechanism/analysis, not a consequence of
   composition alone.

### FL objections

1. The direct two-action identity is sound algebra, but all difficulty has
   moved into `L_L`. A proof must show a future-transcript lower bound against
   every causal learner on a deterministic nonstationary code.
2. The two-block code may be too easy: a learner can use disjoint private
   phases and parallel composition. Until that finite family resists such an
   upper construction, the lemma is poorly motivated.
3. He Prop. 4.3 cannot be cited as the embedding. Its estimator is induced by
   i.i.d. normal context differences. Reusing it for a deterministic block
   shift is a second bridge.
4. A stochastic hard family is unavailable because Chen's positive theorem
   would become a boundary contradiction in regimes where FL dominates the
   nonprivate rate.

### Acceptance condition

Even after a separately authorized model completion, FU needs a new
dependency audit; FL would need a bounded falsifier-first kernel. Neither is
authorized now.

## Reviewer 3 — ICLR Area Chair and research-investment lens

### Recommendation

`NO FORMULATION SELECTION`.

### Significance

The stochastic-versus-adversarial privacy-price boundary is ICLR-relevant.
Either a horizon-independent adversarial upper or a matching growing lower
would materially change understanding.

### Why significance is insufficient

1. A theorem paper cannot be built on an undefined model. The strongest result
   could be disputed immediately by changing norm scales or the JDP output.
2. FU has at least a double-breakthrough profile after model repair.
3. FL has a cleaner one-lemma story, but its finite hard family currently has
   an obvious competing private-phasing hypothesis. No evidence decides it.
4. The phase cannot claim novelty: only five mandatory and one carry-forward
   full text were compared, and fatal Gate 1 properly stopped further spend.
5. Selecting the sole remaining narrative because the source parent had been
   admitted would violate the preregistered selector.

### Paper floor

Neither card clears it. A source-exact theorem statement is a prerequisite,
not a presentational detail.

## Cross-review synthesis

All three reviewers agree on the terminal fact: the source-to-theorem edge is
undefined. Reviewer 2 adds that normalized FU is multiple-bridge; Reviewer 3
adds that normalized FL is not yet investment-grade. No reviewer treats lack
of a found counterexample or collision as positive evidence.

### Strongest reject sentence

“The paper's central theorem has no stable model: the controlling source omits
the scales needed for finite minimax regret and defines future-only JDP, while
the formulation silently uses bounded records and a different protected
transcript.”

### Final Reviewer-2 verdict

`REJECT BOTH FORKS; CLOSE THE SOURCE-EXACT PARENT AT FORMULATION TYPING.`

This is not a theorem that all normalized adversarial-context JDP questions
are unworthy or false.
