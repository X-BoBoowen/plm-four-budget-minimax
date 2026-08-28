# Figure, Table, and Lightweight-Validation Decision

Status: `DESIGN ONLY — NO FIGURE OR EXPERIMENT ARTIFACT AUTHORIZED`.

## Decision summary

| Object | Decision | Placement | Claim supported | Directly generated from analysis? |
|---|---|---|---|---|
| Figure 1: opposing-capacity mechanism | `NECESSARY` | Section 4, main text | the minimum in O/P is an information-capacity threshold rather than an algebraic accident | yes; schematic only, with no simulated data |
| Figure 2: phase/dominant-term slices | `HELPFUL BUT NONESSENTIAL` | Appendix H by default | exponent changes and open-regime persistence | yes; evaluate the certified rate formula on declared slices |
| Table 1: theorem-level prior-work comparison | `NECESSARY` | Section 6, main text | attribution and exact residual scope | yes; source-audited theorem fields only |
| CPU synthetic experiment | `NOT NEEDED` | none | none needed for the theorem claim | not applicable |

## Figure 1 — opposing-capacity mechanism

### Required design

Use two aligned rows with a shared visual grammar.

1. **O row:** outcome approximation `a` enters against propensity stochastic
   capacity `t`. Show the two regimes `a<=t: at` and `a>t: t^2`, with the
   switch at `a=t`.
2. **P row:** propensity approximation `b` enters against outcome stochastic
   capacity `s`. Show `b<=s: bs` and `b>s: s^2`, with the switch at `b=s`.
3. Under both rows, label the causal interpretation: the hidden perturbation
   can grow only until the opposing learner's public class has exhausted its
   stochastic information capacity.
4. Mark O and P as independent native hard orientations. Do not draw P as a
   mirrored proof of O.

### Necessity and risk controls

- **Necessary because:** it makes the controlling insight visible before the
  five-term formula and serves non-specialist Area Chairs.
- **Supports:** Primary claims 2–4 and the Section 4 proof roadmaps.
- **Could mislead if:** arrows imply estimator clipping, causal direction, or
  exact constants; the caption must say the switch is a minimax
  indistinguishability phenomenon and the axes are rate budgets.
- **Generation boundary:** use vector shapes and analytic labels only. No
  numerical curve, empirical points, or implied experiment.

## Figure 2 — phase or dominant-term slices

### Required design if retained

- Use at most two declared two-dimensional slices of
  `q+AB+M+O+P`; fix all unused budgets explicitly.
- Include one O slice and the dual P slice, or a small dominant-term map with
  all ties shown.
- Annotate the polynomial separation ray and a positive-thickening region.

### Placement and risk controls

- **Helpful because:** it makes exponent changes and non-boundary persistence
  concrete.
- **Nonessential because:** the regime table, ray, and thickening corollary
  already certify those claims.
- **Appendix by default:** moving it to the main text requires replacing an
  existing float without reducing the layout reserve below 0.15 page.
- **Could mislead if:** a two-dimensional slice is called the complete
  four-budget phase diagram. Caption and axes must name the fixed budgets and
  call the plot a slice.
- **Generation boundary:** exact symbolic comparisons or certified analytic
  evaluation only; no floating-point boundary may be presented as a theorem.

## Table 1 — closest-result comparison

Use the frozen schema:

`Result | Native input/access | Budget decomposition | Upper | Lower | O/P mechanisms | What is inherited | Residual scope`.

Rows are Gu Appendix A.1, TAME Theorem 3.1/Corollary 3.2,
Jin–Syrgkanis, Jin–Mackey–Syrgkanis, and the present M1 characterization.

- **Necessary because:** the collision neighborhood is dense and the paper
  must cede the four-budget formulation, source lower terms, fuzzy method, and
  TAME upper architecture at theorem-field resolution.
- **Could mislead if:** it uses checkmarks, `better`, `best`, `first`, or
  treats different native interfaces as missing results. Use neutral text and
  exact quantifiers.
- **Evidence boundary:** every cell must trace to the frozen source ledger;
  a blank cell means `not claimed in the cited theorem`, not impossibility.

## CPU synthetic experiment verdict

`NOT NEEDED`.

The contribution is an exact minimax characterization supported by two
audited hard families and a matching measurable upper. A synthetic curve
would merely evaluate the already stated analytic law and cannot strengthen
its quantifiers, novelty, or proof. Figure 1 and the regime table supply the
needed intuition, while Figure 2 can expose selected analytic slices without
creating an empirical evidence track.

The absence of an experiment must be stated as a theory-paper design choice,
not as evidence that experiments would be impossible or uninformative. No
experiment protocol, code, or result is authorized in A0.
