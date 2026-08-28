# G07 Reverse Research Design: ICLR Acceptance Targets

These are branch-specific minimum paper bars, not forecasts and not rankings. A theorem may be mathematically correct yet fall below the relevant bar.

## 1. Linear-upper branch

### Minimum ICLR main result

An acceptable main result must:

- retain the frozen finite-horizon, known-feature, unsquared uniform-IBE, adaptive offline-tuple and feature-mean single-policy coverage assumptions;
- assume only that at least one covered comparator is globally optimal, without revealing it, its actions or its occupancy;
- replace the anchor's `sqrt(epsilon_BE)` approximation term by `\widetilde O(epsilon_BE)` with a separate finite-sample term and a correct `epsilon_BE=0` endpoint;
- give a polynomial-time learner in the ordinary finite-input model, or pair an information-theoretic linear theorem with a rigorous statistical--computational separation under the *same* learner information;
- introduce a reusable object explaining why optimality removes first-order ambiguity, such as a one-sided Bellman certificate or an equivalent non-smoothing principle;
- show that the argument is not a constant-level improvement of anchor Lemma B.4 and does not hide stronger closure or coverage;
- include at least one separation/example proving the new optimality structure is absent for arbitrary comparators.

Matching minimax lower constants are not required, because the exact square-root lower and exact linear upper are opposing branches. A structural necessity or an arbitrary-comparator separation is required to make the result a paper rather than a lemma.

### Workshop/appendix-level outcomes

- linear IBE with known `pi*`, known optimal actions or direct optimal-occupancy samples;
- linear IBE under policy completeness, linear-MDP realizability, exact `Q*` realizability, all-action/covariance coverage or a simulator;
- an exponential-time existence result without a proved complexity boundary;
- a better polynomial in `d,H,C`, constant or logarithm while keeping the square-root exponent;
- a population-only inequality that cannot be connected to the tuple learner.

### `KILL BELOW THIS BAR`

**Kill the linear-upper program if no exact-setting, learner-observable route to a linear unsquared-IBE term exists.** Relabeling a stronger-assumption theorem as the original answer is prohibited.

## 2. Square-root-lower branch

### Minimum ICLR main result

An acceptable main result must:

- quantify over every offline learner, including unbounded-time randomized algorithms;
- use the exact frozen data and IBE definitions;
- give each true MDP a globally optimal policy with `C_{D,pi*}=O(1)` under the anchor's feature-mean coefficient;
- prove `Omega(sqrt(epsilon_BE))` expected value loss as `n->infinity`, plus a compatible statistical term if exact matching to Theorem 3.1 is claimed;
- keep `H,d,|A|` constant or genuinely low dimensional; any growth with `1/epsilon_BE` must be essential and explicitly charged;
- expose a transparent information-hiding principle, not merely modify action labels in Appendix D;
- verify uniform IBE over the entire backup-parameter set, observational indistinguishability, bounded rewards and global optimality separately;
- explain the general impossibility message: why a covered optimal *mean feature* can fail to identify statewise optimal decisions.

A clean constant-dimensional family matching the anchor exponent is sufficient without a new upper bound because Theorem 3.1 already supplies the matching exact-setting upper when the comparator is optimal.

### Reviewer-2-vulnerable outcomes

- a nonoptimal, locally optimal or only `Delta`-optimal comparator;
- `C` growing as `1/sqrt(epsilon_BE)`;
- dimension, horizon or action count hiding the lower-rate exponent;
- indistinguishability created by withholding information that Assumption 2.3 actually reveals;
- an IBE check only at `Q*` instead of uniformly over all backup parameters;
- a tailored gadget with no articulated aggregate-versus-conditional identifiability principle.

### `KILL BELOW THIS BAR`

**Kill the square-root-lower program if optimality, constant coverage, uniform low IBE and persistent observational ambiguity cannot coexist in the same family.** A near miss on any one of those conjuncts does not answer G07.

## 3. Characterization branch

### Minimum ICLR main result

An acceptable characterization must:

- define a control quantity before the learner's output and independently of final suboptimality;
- have a natural ML interpretation such as decision-boundary mass or local optimal-occupancy sensitivity;
- be computable or transparently interpretable in the anchor upper regime, anchor lower regime, an exact linear model/full-coverage regime and at least one nontrivial intermediate class;
- cover the exact G07 fork by showing which values/branches allow linear IBE and which permit or force square root;
- prove matching upper/lower dependence, or a necessity-and-sufficiency dichotomy up to stated polynomial/log factors;
- handle nonunique optima and harmless action ties without artificial blow-up;
- remain inequivalent to merely assuming stronger coverage, realizability or completeness;
- identify a new lemma or sensitivity principle that can transfer beyond the anchor notation.

For G07-I03 specifically, a uniform positive-gap upper alone is insufficient; the required contribution is a margin-indexed IBE exponent with a matching lower curve. For G07-I04, a local full-rank condition alone is insufficient; the required contribution is a first- versus second-order tangent-contact law and a proof it is not standard concentrability in disguise.

### Circularity audit

A proposed parameter fails immediately if:

- it is defined as the minimax regret or the best achievable bound;
- it uses the learned policy's final error;
- its only theorem is true by substituting its definition;
- value weighting needed to make it useful turns it into an existing decision coefficient;
- it can be algebraically reduced to a standard coverage coefficient without a new interaction term.

### `KILL BELOW THIS BAR`

**Kill a characterization if it yields only a one-way sufficient condition, an existing coefficient under new notation, or a phase diagram without matching hard regimes.** Natural naming is not a theoretical contribution.

## 4. Approximately-optimal interpolation bar

Although not one of the three mandatory branches, G07-I06 has its own nonnegotiable floor:

- the comparator's `Delta` must change the IBE exponent or learnability threshold;
- the result must compare directly to the covered `pi_Delta` and keep statistical error separate;
- both `Delta=0` and constant-`Delta` endpoints must recover the intended exact/arbitrary regimes;
- a matching two-parameter lower family or a proved discontinuity is required.

### `KILL BELOW THIS BAR`

**Kill if the result is `existing bound + Delta`, follows directly from the performance-difference lemma, or has only an upper-bound interpolation guessed from endpoint algebra.**

## 5. Statistical--computational separation bar

Any future revival of G07-I07 would need:

- an explicit finite-input bit model and exact learner information;
- a polynomial-sample information-theoretic learner under the frozen tuple assumptions;
- a runtime, sample or oracle separation named unambiguously;
- a baseline-preserving reduction or oracle barrier;
- a stated `NP != RP`, rETH or cryptographic assumption when used;
- verification that the reduction retains low uniform IBE, a covered global optimum and no simulator/query access.

### `KILL BELOW THIS BAR`

**The current program is killed because no such reduction or barrier was found. Generic linear-RL hardness under a different query model is not evidence.**

## 6. Portfolio-wide minimum completeness

No surviving program clears an ICLR bar through a standalone rate statement. A full theory story needs:

1. a precise main theorem at the branch bar;
2. a genuinely new proof object or hard-family principle;
3. exact comparison to both anchor theorems;
4. collision-safe positioning against the 2021--2026 margin, occupancy, robust-decision and hardness literature;
5. extreme-case and nonunique-optimum treatment;
6. enough matching evidence to show the rate/condition is structural rather than an artifact.

These standards are inputs to a later Idea Tournament. They do not select a branch.
