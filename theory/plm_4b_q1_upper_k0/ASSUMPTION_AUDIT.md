# K0 Assumption Audit

| Item | Status | Effect |
|---|---|---|
| bounded PLM residuals and functions | inherited | supplies contraction and conditional Hoeffding envelopes |
| independent D1/D2 split | inherited | permits nested conditioning |
| M1 countable Borel representation | inherited | makes suprema/events and fitted substitutions measurable |
| individual all-radii bounds for `Delta G_mu,Delta G_pi` | inherited | only empirical-process complexity input |
| exact ERM | not used | objective-value `tau_n` appears explicitly |
| entropy/VC/Donsker | not used | no new assumption |
| convexity/star shape/compactness | not used | subradius treatment uses class inclusion |
| joint-product complexity | not used | no actual term has two varying class indices |
| cross-pair measurability | not used | theorem is per fixed Q1 pair |

The proof uses a standard Bernstein concentration inequality for a countable
empirical-process supremum after symmetrization; this is a proof tool, not an
assumption.  Added assumptions: `0`.  Removed or silently strengthened
assumptions: `0`.

