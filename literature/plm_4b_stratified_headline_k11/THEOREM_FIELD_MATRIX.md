# Theorem field matrix

Closest comparison: Gu–Yin–Cai–Fan (2026), Theorem A.1, supplemented by Gu (2026) TAME Proposition 2.3 and Corollary 3.2.

| Field | Our frozen theorem | Closest theorem(s) | Exact difference | Why difference matters |
|---|---|---|---|---|
| Statistical model | bounded PLM with explicit treatment/residual/outcome envelopes and conditional variance interval | bounded PLM in Gu A.1; TAME PLM | normalizations/ranges are related but not silently identified | determines whether saturation is legal |
| Variance assumption | full E/I/S geometry, including equality \(v_-=B_0^2\) | Gu A.1 assumes a well-conditioned constant variance in its stated range; TAME does not state this envelope-equality phase split | our equality stratum forces discrete residual and \(\pi=0\) | yields a different identification regime |
| Envelope geometry | \(|T|,|u|\le B_0\) used jointly | boundedness/variance assumptions with different parameterization | exact legal parameter ranges differ | prevents claiming a contradiction to source theorems |
| Public classes | two known M1 class representations | black-box classes/learners | M1 makes measurability and outer pair explicit | supports an information-theoretic public selector |
| One/two learners | two nuisance directions, independently budgeted | TAME Prop. 2.3 primarily shared/one-learner scale; Cor. 3.2 discusses two learners | four independent radii are retained in both upper and lower | exposes directional regimes hidden by a common scale |
| Four budgets | \((a,s,b,t)\) independently varied | Gu A.1 states four errors; TAME headline collapses stochastic structure | ours proves matching law over full cube | essential for O/P separation |
| Minimax order | \(\sup_\Gamma\inf_{\delta_\Gamma}\sup_P\) | Gu A.1 has a statement-level analogous order; other works often condition on given black-box estimates/oracles | exact public-pair interface differs | avoids an estimator chosen with hidden law information |
| Loss | expected absolute error | Gu A.1 expected absolute; several other works use quantile/high-probability risk | matched only where stated | collision requires same loss |
| Sample size | \(N=2n\), all \(n\ge1\) | Gu A.1 uses \(2n\); others vary | matched to closest theorem | rules out asymptotic-only substitution |
| Upper rate | \(q+AB+M+O+P\) | Gu A.1 gives a nonmatching upper expression; TAME Cor. 3.2 gives a closely related two-learner oracle upper | our K3-R1 is a complete public Borel selector for the frozen rate | upper architecture is largely prior-inspired, not the core novelty claim |
| Lower rate | matching \(q+AB+M+O+P\) in I | Gu A.1 lower is \(q+AB+M\); shared-scale TAME lower collapses terms | O/P are absent from the closest four-budget lower | they can dominate its lower by unbounded factors |
| O/P asymmetric terms | \(t(a\wedge t)\), \(s(b\wedge s)\) separately | no inspected theorem states both as necessary terms in this native four-budget model | directional approximation/stochastic cross-obstructions | distinguish two black-box learner directions |
| Saturation regime | exact parametric \(q\) law and explicit constants | no inspected theorem provides the same envelope-saturation statement | nuisance interactions disappear at equality | variance slack becomes a mechanism condition |
| All-\(n\) | yes | Gu A.1 statement yes; many ancestors asymptotic | matched where applicable | avoids a merely local asymptotic claim |
| Proof availability | complete project proofs for all imported components | Gu A.1 source bundle omits the supplement containing A.1 proof | project theorem does not depend on source proof | removes an import gap, but is not itself a novelty argument |

