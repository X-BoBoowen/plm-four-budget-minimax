# PMOE-C0 Source-Gap Exactness Audit

## Audited source-level question

> In the original Chowdhury et al. patch-level MoE and joint SGD, can the
> proper-routing assumption be derived from training dynamics so that the
> conditional sample-efficiency result becomes a genuine end-to-end theorem?

## Field-level answer

The **routing-dynamics question is source-real**: the authors explicitly say
that theoretical verification of Assumption 4.4 is future work. The **claimed
one-step closure is not source-supported**: Assumption 4.4, as printed, does
not guarantee enough post-entry iterations for the proof of Theorem F.5, and
the source's gate equation is internally inconsistent.

## R4-C02 versus the source

| Field | Assumption 4.4 | Frozen R4-C02 central lemma | Verdict |
|---|---|---|---|
| Entry time | `exists T'<T` | `T'<=T/2` | R4 is strictly stronger |
| Expert identity | `for all t, exists s(t)` | fixed `s_+`,`s_-` for all later times | R4 is strictly stronger |
| Class witnesses | may coincide | presented as two fixed witnesses | different |
| Input quantifier | all population inputs | all source-distribution inputs | aligned in scope |
| Probability | assumption itself is deterministic | high probability over data/init/minibatches | added probabilistic theorem |
| Routing property | inclusion plus weak maximal gate | persistent proper routing/cone language | R4 adds persistence structure |
| Margin | none | cone-oriented proof target | not equivalent |
| Timely downstream use | not guaranteed | `T/2` leaves a post-entry budget | R4 silently repairs a source gap |

> `R4-C02 FORMULATION MISMATCH — HISTORICAL CARD REMAINS CLOSED`

The corrected falsifier semantics does not revive or modify the Card.

## Is Assumption 4.4 the only nonstandard gap?

No. The source supplies conditional expert-coupling and descent lemmas, but a
valid end-to-end claim still needs all of the following to line up:

1. a quantitatively early joint routing-entry result;
2. persistence under router/expert updates and minibatch noise;
3. a uniform statement over the full population pattern balls;
4. enough remaining iterations for H.4/F.5 loss descent;
5. a source-consistent resolution of Top-`l` ties and Equation (4).

Items 1--3 are not contained in the printed Assumption 4.4 as a single
quantified event. Item 4 is a defect in the claimed downstream implication.

## Sufficiency versus native behavior

Assumption 4.4 is a sufficient routing certificate, not a characterization of
native joint SGD. Because the witnessing expert may change at each step, it
does not even state persistent semantic specialization of one expert. The
weak-max condition gives no robust margin and can hold or fail discontinuously
at a tie. The source experiments support plausibility only; they do not supply
the population and probability quantifiers.

## Gate result

The exact source supports an open routing-dynamics problem but not the claimed
formulation “prove Assumption 4.4 and Theorem 4.5 follows verbatim.” Under the
frozen terminal priority, this is a source-support failure rather than an
invitation to repair the theorem.

