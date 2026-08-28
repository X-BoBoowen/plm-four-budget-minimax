# K6 Proof Audit

| Obligation | Evidence | Verdict |
|---|---|---|
| frozen authority/protocol | hashes and zero amendments | PASS |
| immutable parameter legality | explicit tuple-only inequalities | PASS |
| exact common variance | K5 three-point moments for both means | PASS |
| PLM and all envelopes | binary outcome and strict mean margin | PASS |
| matching outcome marginal | `-Delta eta+kappa=gamma` | PASS |
| matching `TY` moment | `Delta v0=2eta gamma` | PASS |
| all raw masses | six-atom positivity and normalization | PASS |
| common reference | exact side/zero-atom identity | PASS |
| G1 kernel | exact algebraic expression and `O(s^2)` bound | PASS |
| G2 kernel | direct six-mass multiplication and Walsh blocks | PASS |
| G1/G2 agreement | exact formulas plus high-precision falsifier | PASS |
| mixture divergence | exact chi-square formula and frozen-`p` exponential bound | PASS |
| public pair/budgets | approximation, all-radii complexity, M1 | PASS |
| Q1 testing order | one common pair; Bayes average below law supremum | PASS |
| native interior `q` lower | independent two-point Le Cam family | PASS |
| all-`n` closure | exhaustive branch split; maximum only | PASS |
| assumption drift | none | PASS |
| protected artifacts | preterminal hashes match; fresh final check remains required | PASS PRECHECK |

## Proof dependency graph

```text
K5 channel
 -> raw P labels
 -> common reference
 -> G1 and G2
 -> fuzzy TV
 -> nonparametric Le Cam

native q family
 -> parametric Le Cam

nonparametric Le Cam + native q (maximum, never sum)
 -> all-n P theorem.
```

## Strongest theorem-failure point

If the P theorem were false, the most plausible remaining failure would be a
normalization mismatch in the frozen definition of localized Rademacher
complexity, because the exponentially large public class must still satisfy
the exact all-radii budget. K6 avoids shorthand here: it uses the actual
class cardinality, envelope `2kappa`, complexity sample size `n`, and
`N=2n` only in `p`. Under the frozen definition, the resulting ratio is at
most `23s/192`, so this attack does not survive.

The final protected-hash and last-write checks remain administrative gates
and will be rerun after `PROJECT_STATE.md` is written last.
