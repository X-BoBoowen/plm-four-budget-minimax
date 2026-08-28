# Public-Class Envelope Repair Options

## Defect to be repaired

The C2 authoritative law field bounds

\[
|Y|,|T|,|\beta_0|,|\mu_0|,|\pi_0|,|u|,|\varepsilon|\le B_0,
\]

but does not bound every candidate in `G_mu` or `G_pi`. Approximation and positive-radius localized Rademacher conditions do not imply a pointwise envelope. Hence the C2 assertion that `J_mu` has envelope `8B0` is unsupported uniformly over the outer public-pair supremum.

The options below are judged in the preregistered order: correctness, weakest transparent assumption, outer-supremum uniformity, proof cleanliness, and M1/Q1 consistency.

## E1: all public candidates are bounded by B0

### Formulation

For every admissible represented public pair and every `x`, require

\[
\sup_{g\in\mathcal G_\mu\cup\mathcal G_\pi}|g(x)|\le B_0,
\]

including every element of the supplied countable representations.

### What closes

- `Delta G` has envelope `2B0`.
- `J_mu={gamma T+f(X): |gamma|<=6, f in Delta G_mu}` has envelope `8B0`.
- Pointwise density transfers population approximation through dominated convergence.
- Multiplier, square-process, Bernstein-range, and empirical-objective constants are fixed-tuple constants.
- Every current lower public dictionary is already bounded by a small fixed multiple below `B0`.

### Cost

This is a simple and correct field completion, but it ties learner candidate ranges to the law envelope even when a different fixed candidate envelope would suffice. It is therefore stronger than necessary.

### Disposition

`VALID BUT NOT SELECTED` because E2 is strictly weaker while remaining transparent and fully auditable.

## E2: separate fixed public-class envelope

### Formulation

Replace the fixed tuple by

\[
\rho=(B_0,B_{\mathcal G},v_-,v_+,c_{\rm rad}),
\qquad B_{\mathcal G}>0,
\]

and require, for every admissible public pair and every `x`,

\[
\sup_{g\in\mathcal G_\mu\cup\mathcal G_\pi}|g(x)|\le B_{\mathcal G}.
\]

The same pointwise bound applies to the supplied countable representations. All theorem constants may depend on this fixed enlarged tuple, never on `n,a,s,b,t,Gamma,P`.

### Required propagated envelopes

- `Delta G_mu` and `Delta G_pi`: `2 B_G`.
- joint class `J_mu`: `B_J=6B0+2B_G`.
- propensity-fit error: `B_pi=B0+B_G`.
- fitted conditional-mean initialization: `|beta_hat pi_hat+mu_hat|<=4B_G`, whereas `|m0|=|E(Y|X)|<=B0`; use `B_all=B0+4B_G`.
- all multiplier, square, domination, and objective bounds depend only on fixed `(B0,B_G,v_-,v_+,c_rad)`.

### Lower-family preservation

Use

\[
\lambda_\rho=\min\{1,192c_{\rm rad}/23,128B_{\mathcal G}\}>0.
\]

For P, the largest public outcome candidate satisfies `kappa<=lambda_rho/128<=B_G`. For O, `gamma<=lambda_rho/256<=B_G/2`. For M, both public amplitudes are at most `lambda_rho/256`. The q and ab pairs are singleton zero classes. Thus every hard family remains legal; only fixed lower constants decrease, and every budget exponent and rate term is unchanged.

### Cost

The theorem field gains one explicit regularity coordinate and the previously implicit class-envelope restriction becomes visible. This is a real narrowing/completion relative to the literal C2 field, not a typesetting fix. It is weaker than E1 and cleanly preserves Q1 because the new constant is fixed before the outer public-pair supremum.

### Disposition

`SELECTED`, subject to the independent spike, lower-membership, Lemma 5, and mutation audits.

## E3: clipping without a field restriction

### Candidate route

Clip every public candidate to the truth envelope and optimize over the clipped represented class. Pointwise projection onto `[-B0,B0]` does not increase squared approximation error to a truth already in that interval, and clipping preserves measurable evaluation.

### Fatal missing implication

The proof assumes localized complexity for the original difference class on original `L2` balls. For clipped candidates `C(g)`,

\[
\|C(g)-C(g')\|_2\le r
\]

does not imply `||g-g'||_2<=r`. Therefore the clipped local ball can have a larger preimage than the original local ball. Global contraction does not establish the required localized bound. Closing this route would require a new localized-complexity assumption on the clipped class, star-shaped/scaling structure, or another oracle/representation theorem, each forbidden by the phase.

### Disposition

`REJECTED`. “Clipping is a contraction” is insufficient for the exact localized premise used by Lemma 5.

## Tournament decision

E2 is the unique selected option. It is correct, weaker than E1, uniform over Q1, explicit about constant dependence, compatible with M1 representations, and it preserves every hard-family order after one fixed-tuple rescaling. E3 fails its central transfer obligation.

