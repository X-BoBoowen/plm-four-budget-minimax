# Independent Proof Audit and Red Team

Performed only after the positive P/O/M derivations were complete.

## 1. Line-by-line implication audit

1. `c>0` implies `lambda=min{1,192c/23}` lies in `(0,1]`.
2. Finite-class envelopes are linear in the rescaled coefficients.
3. Global Massart bounds dominate every localized subclass.
4. Division by `3r` is maximized at the smallest permitted positive radius.
5. The four active normalized coefficients are at most `c` times their declared budget.
6. Recomputed target identities give fixed losses `lambda`, `lambda`, and `lambda^2`, without a budget exponent change.
7. Exact variance uses the recomputed channel mean and remains `v_0`.
8. Common-reference identities are algebraic equalities after rescaling.
9. Original Gram upper bounds remain valid; unchanged dictionaries then preserve or improve chi-square/TV.
10. Le Cam converts the rescaled gaps using the same fixed TV margins.

The nonparametric rescaling implications use none of the inactive S-001/S-002/M-002/M-003/M-004 issues. The all-`n` rate splice still cites the pre-existing scalar lower, so its non-`c_rad` target-range validity remains explicitly conditional on RN-001/S-002; K0 proves only that the scalar pair's public classes satisfy the `c_rad` constraints.

## 2. Assumption-use audit

- `c_rad>0` is used only to make `lambda>0`.
- `0<v_-<B_0^2` is used to make `m_rho>0` and define the strict-interior channel.
- `m_rho<=1/64` supplies the displayed O/M propensity complexity coefficient.
- Public budgets enter exactly as in the old family; the new factor uses fixed `rho` only.
- No learner sees `lambda` beyond already public `rho`, and no learner sees the hard label, sign, or coordinate.
- Countable representation is immediate because every pair is finite.

## 3. Quantifier-order audit

For each fixed positive `rho`, define `lambda_rho` once. Then for every `n` and budget tuple, construct the component's public pair before the latent draw. The lower constant is chosen after fixing `rho` but before `n` and budgets. Each component enters the same `sup_Gamma inf_delta_Gamma sup_P`; no exchange and no sum of separate Bayes risks occurs.

## 4. Reviewer Ω replay

- **Original Ω attack:** at small `c`, unscaled P has coefficient `23/192`, O/M have `23/384`, so membership is unproved.
- **Replay with no scaling:** exact tests reproduce the failure at `c=1/100`.
- **Replay with frozen scaling:** P becomes `(23/192)lambda<=c`; O/M become `(23/384)lambda<=c/2`. The earliest failed step is repaired for every positive `c`.
- **Ω-T02 replay:** at zero no positive scaling exists and class collapse produces a direct theorem contradiction. The correct response is an explicit positive domain, not a zero-case certificate.

## 5. Attempts to violate a repaired component lower

1. **Tiny positive `c`:** `lambda` is tiny but positive; the target constant is tiny but fixed. No threshold appears.
2. **Maximum localization radius:** using a larger radius only enlarges the localized set toward the global class while increasing the denominator; the global-over-smallest-radius certificate remains valid.
3. **Ceiling entropy:** paying `log 2` for `ceil` still fits the `129N budget^2` bound at the active boundary.
4. **P common reference after scaling only outcome amplitude:** both sides scale by exactly `lambda`; identity survives.
5. **O scaling with unscaled outcome approximation:** the target is recomputed with the new treatment amplitude; identity and approximation both survive.
6. **M simultaneous budgets:** scaling both amplitudes certifies both denominators separately and leaves a `lambda^2` gap.
7. **TV failure:** no Gram upper bound increases and `p` does not shrink; the old TV bound remains conservative.
8. **Zero/small cells:** interaction target is zero or q-dominated; the c-rad membership of singleton splice classes is zero at positive radii.

No counterexample to the positive-`c_rad` membership repair was found. This non-hit is not the proof; the preceding universal inequalities are.

## 6. Does the repair merely change constants or shrink the theorem field?

For each fixed positive `c_rad`, it changes only component constants and leaves the native input, budgets, rate exponents, and minimax order unchanged. Relative to the literal manuscript, however, adding `c_rad>0` removes negative/zero tuples. That is a real theorem-field correction because zero is a qualitatively different class-collapse stratum.

## 7. Most likely failure location if this audit were wrong

Within the active positive-`c_rad` repair, the most plausible error would be **amplitude-to-target/common-reference propagation**, especially P's one-sided scaling and M's two-sided `lambda^2` gap. Those identities were therefore checked exactly. Dictionary entropy is unchanged and explicitly pays the ceiling; TV only improves under the retained Gram bounds.

For the manuscript's complete all-`n` lower, the largest remaining danger is instead the **scalar all-`n` splice**, because RN-001/S-002 is already a verified inactive issue. That is not a failure of the `c_rad` repair and is not repaired here.

## Audit disposition

`Ω-T01 RESOLVED FOR EVERY FIXED c_rad>0; Ω-T02 CONFIRMED AS A MISSING POSITIVE-DOMAIN CONDITION.`

This disposition earns zero human-audit credit and does not make the candidate proof-complete.
