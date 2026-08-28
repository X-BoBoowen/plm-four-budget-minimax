# K5 Assumption Audit

## A1 — Law-nonempty compatibility

```text
Assumption: v_-<=B0^2 and the outer pair set contains only Gamma with nonempty P_rho(Gamma).
Mathematical role: excludes E and makes every minimax supremum a genuine risk object.
Exact step where used: definition of R_{n,rho}^pair and every universal law statement.
Is it implied by old model: no; the old numerical declaration allowed v_->B0^2.
Is it strictly stronger: yes as a scope convention, but it removes only impossible experiments.
Can it be weakened: not without defining a nonstandard value for empty-law risk.
Does it exclude real ML regimes: no; E has no data-generating law.
Does its constant degenerate near saturation: not applicable.
Closest standard assumption: nonempty statistical model / compatible parameter space.
Reviewer-2 attack: this should have been stated from the beginning.
Verdict: necessary and scientifically neutral; future theorem must state it explicitly.
```

## A2 — Strict-interior lower endpoint

```text
Assumption: 0<v_-<B0^2.
Mathematical role: ensures the adversary may choose one exact variance v0=v_- with a positive, uniform propensity-mean interval.
Exact step where used: construction of g_rho, M_rho and L_rho in the three-point kernel.
Is it implied by old model: no.
Is it strictly stronger: yes than law-nonempty compatibility; it removes S as an interior headline domain.
Can it be weakened: no for any theorem requiring a positive nonzero-mean lower family under the shared tight envelope; S forces pi=0.
Does it exclude real ML regimes: it excludes only tuples whose lower variance endpoint exactly saturates the public residual envelope; it does not ban saturated laws when the interval also contains an interior value.
Does its constant degenerate near saturation: yes; M_rho<=[B0-sqrt(v_-)]/4 tends to zero.
Closest standard assumption: strict overlap/nondegeneracy margin inside a bounded support, with constants allowed to depend on the regularity tuple.
Reviewer-2 attack: adopted only after the original theorem failed and therefore looks post hoc.
Verdict: mathematically exact and potentially mild, but acceptable only if paired with the explicit S theorem and full new lower certificates.
```

## A3 — Quantitative interior margin

```text
Assumption: v_-<=(B0-kappa)^2 for a declared kappa>0.
Mathematical role: prevents lower constants from collapsing and gives M_rho>=min{1/64,v_-/(4B0),kappa/4}.
Exact step where used: a uniform-in-stratum lower constant rather than a tuple-dependent one.
Is it implied by old model: no.
Is it strictly stronger: yes than A2.
Can it be weakened: yes to A2 when constants may depend on rho, as in the frozen theorem convention.
Does it exclude real ML regimes: potentially; it discards near-saturation but nondegenerate channels.
Does its constant degenerate near saturation: no only because it excludes that limit.
Closest standard assumption: quantitative overlap/support-margin condition.
Reviewer-2 attack: arbitrary rescue margin chosen for proof convenience.
Verdict: not recommended for the present theorem target.
```

## A4 — Native channel-existence formulation

```text
Assumption: there exist public v0,L,M with M>0, v0 in [v_-,v_+], v0+M^2<=L^2, LM<=v0, and L+M<=B0.
Mathematical role: directly states the support/moment resource needed by the three-point lower skeleton.
Exact step where used: nonnegativity and T/u envelope proof.
Is it implied by old model: no.
Is it strictly stronger: relative to compatibility, yes; under the frozen shared envelope it is equivalent to A2.
Can it be weakened: algebraically it can be reparameterized, but positive M is indispensable.
Does it exclude real ML regimes: only S under the shared envelope, but the formulation is construction-shaped.
Does its constant degenerate near saturation: M must tend to zero.
Closest standard assumption: existence of an interior submodel / local least-favorable path.
Reviewer-2 attack: theorem assumptions should describe data-generating structure, not encode a chosen proof device.
Verdict: useful as a proof lemma, inferior to A2 as headline language.
```

## A5 — Separate treatment/residual envelopes

```text
Assumption: replace the common B0 by distinct support controls or impose an independent treatment-support margin.
Mathematical role: can prevent residual saturation from forcing pi=0.
Exact step where used: changes the saturation identification implication.
Is it implied by old model: no.
Is it strictly stronger: it is a different model, not a mere strengthening.
Can it be weakened: T1/T2 avoid it entirely.
Does it exclude real ML regimes: depends on the new model; not audited here.
Does its constant degenerate near saturation: model-dependent.
Closest standard assumption: separate bounded-noise and covariate/treatment envelopes.
Reviewer-2 attack: moving the goalposts to save the formula.
Verdict: T3 only; reject in K5.
```

## Required interpretive answers

1. `v_-<B0^2` excludes exactly the tuple whose admissible variance set starts at the maximal variance permitted by `|u|<=B0`; it does not exclude all laws with `v=B0^2` from an interior tuple.
2. If `B0` is a conservative common envelope, strict interior is typically mild because actual residual support is well inside it.
3. If `B0` is tight, the usable mean amplitude and any derived lower constant shrink at least linearly in `B0-sqrt(v_-)`.
4. Law-nonempty compatibility must be explicit, not hidden in “fixed regularity tuple.”
5. The most native alternative is an interior-submodel/channel-existence condition, but A2 is equivalent here and easier to interpret; a quantitative `kappa` margin is stronger than needed.

