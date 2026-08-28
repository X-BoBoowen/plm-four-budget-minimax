# G07 Phase 3A Dependency Graph

## Freeze Header

- Scope: G07-I01, G07-I02, G07-I03, G07-I04, G07-I06
- Purpose: prevent dependent theorem branches from being valued as independent
  research lotteries.
- Freeze rule: this graph becomes immutable when its SHA-256 is logged in
  `DECISION_LOG.md` as `FROZEN BEFORE OBSERVATION`.

## 1. Logical Graph

```mermaid
flowchart TD
    B["Frozen exact G07 baseline"] --> I01["I01: exact linear upper"]
    B --> I02["I02: exact square-root lower"]
    I01 -. "linear endpoint at Delta=0" .-> I06["I06: geometric-mean interpolation"]
    I02 -. "certified exact lower contradicts Delta=0 endpoint" .-> X06["I06 current theorem killed"]
    I01 -. "changes value, not logical existence" .-> I03["I03: margin exponent"]
    I02 -. "changes value, not logical existence" .-> I03
    I01 -. "changes value, not logical existence" .-> I04["I04: transversality"]
    I02 -. "changes value, not logical existence" .-> I04
    P12["Shared exact-fork probe"] --> I01
    P12 --> I02
    P12 --> I06
    P03["Margin localization/collision audit"] --> I03
    P03 -. "need for local geometry" .-> I04
    P04["Five-class geometry audit"] --> I04
    P04 -. "local ambiguity evidence" .-> I06
    P06["Interpolation stress tests"] --> I06
    P06 -. "small-Delta lower mechanism" .-> I02
```

Arrows denote logical or evidential dependence, not automatic status
propagation. Every propagated update must still meet the receiving idea's frozen
gate.

## 2. Exact Fork: I01 versus I02

I01 and I02 give incompatible complete answers to the same exact-baseline rate
question:

- a proved I01 linear upper excludes I02's `Omega(sqrt(epsilon_BE))` minimax
  lower under the same quantifiers;
- a proved I02 lower excludes I01's linear candidate theorem.

They remain distinct research programs in Phase 3A:

| Dimension | I01 program | I02 program |
|---|---|---|
| Structural insight | covered global optimality supplies a one-sided cancellation/identifiability certificate | mean cancellation hides conditional optimal decisions despite covered global optimality |
| Required new object | optimality-aware one-sided Bellman/occupancy certificate | globally optimal mean-cancelled indistinguishable family |
| Main obstacle | convert a mean feature constraint into uniform control without completeness | satisfy optimality, coverage, uniform IBE, and observation equivalence simultaneously |
| Paper story | a new linear-robustness principle and efficient learner | the exact statistical barrier persists despite optimal comparator coverage |

Thus they may both advance only as answer branches with separate first proof
obligations. They are not merged into an ambiguous “solve the exact case” idea,
and their expected values are not added as independent probabilities.

## 3. I06 Dependence on the Exact Fork

The current I06 formula is

`sqrt(epsilon_BE (epsilon_BE + Delta))`.

At `Delta=0` it equals `epsilon_BE`, so its theorem contains I01's linear exact
endpoint. Therefore:

1. I06 cannot be more credible than its `Delta=0` endpoint.
2. A proof-audited I02 exact lower kills I06's current theorem immediately.
3. A merely unsuccessful I01 probe does not by itself kill I06; I06 must still be
   attacked by its own stress tests.
4. Evidence of square-root behavior at every positive `Delta` suggests a
   discontinuity or threshold, but that is a different theorem and a new idea.
   It cannot inherit G07-I06's status or become a Phase 3A replacement.
5. Even if I01 advances, I06 remains dominated unless it supplies a structural
   inequality explaining the entire `Delta` curve and a matching lower route.

## 4. I03 Dependence and Value Changes

I03 is logically compatible with either exact-fork answer:

- if I01 is true, an exponent below one at finite margin parameter risks being a
  loose degradation of an already-linear exact result, so I03's paper value
  falls unless it explains a distinct noisy/near-tie regime;
- if I02 is true, a valid margin curve could explain how additional structure
  improves the square-root endpoint, so conditional value rises;
- neither fork result proves or refutes I03's margin assumption, localization
  step, or matching exponent.

The I03 localization audit may inform I04: if mean coverage cannot localize
near-tie states, a valid future characterization must encode more than a tail
condition. This is reverse evidence only and does not rescue I04.

## 5. I04 Dependence and Value Changes

I04 is also logically compatible with either exact-fork answer:

- if I01 is true universally under the exact baseline, a parameter purporting to
  characterize linear versus square-root behavior is unnecessary or must be
  redirected to a different comparator regime, which would require a new ID;
- if I02 is true, a nontrivial extra geometric condition could separate hard and
  easy subclasses, increasing I04's conditional value;
- neither answer validates the proposed `kappa_*(r)` definition.

The I04 five-class audit can update I06 only by showing whether global comparator
suboptimality controls local occupancy ambiguity. A span/covariance-scale failure
weakens I06's scalar-`Delta` story but is not an automatic I06 fatal gate.

## 6. Shared Probes and Permitted Credibility Updates

| Probe | Primary ideas | Permitted secondary update | Forbidden inference |
|---|---|---|---|
| I01/I02 three-family feasibility | I01, I02 | I06 endpoint consistency; I03/I04 conditional paper value | no witness proves I01 |
| I03 margin collision/localization | I03 | evidence about need for a local geometric object in I04 | known classification rate proves sequential theorem |
| I04 five-class geometry | I04 | evidence about whether local ambiguity is controlled in I06 | projection angle proves statistical learnability |
| I06 scaling/rare-branch/mixture | I06 | possible construction ingredient for I02 | failed construction proves continuous interpolation |
| targeted theorem search | searched idea | exact-fork/value context when assumptions truly match | title similarity establishes collision |

## 7. Dominance Relations

Dominance is conditional on theorem identity and evidence, not a numerical-score
shortcut.

1. **I01 dominates I06 at the exact endpoint.** I06 contains I01 at `Delta=0`
   and adds more quantifiers. Without an independently justified nontrivial
   interpolation and matching lower, I06 is strictly more fragile and cannot be
   advanced merely because I01 advances.
2. **I02 refutes rather than dominates I01 if proved.** The two programs answer
   opposite sides and have different reusable outputs; neither is treated as a
   weaker version of the other before resolution.
3. **A universal I01 result would dominate I04's proposed easy/hard
   characterization under the same exact baseline.** It would remove the need
   for `kappa_*(r)` as a rate separator, though geometric lemmas could retain
   independent value only under a new theorem identity.
4. **A theorem-level prior result dominates a candidate** when it has equal or
   weaker assumptions, equal or stronger conclusions, and no material loss in
   efficiency or parameter dependence.
5. **A standard coverage or metric-regularity parameter dominates I04** if
   `kappa_*(r)` is quantitatively equivalent and offers no new observable
   implication, algorithm, or lower characterization.
6. **A known margin theorem dominates I03** if it already gives the same exponent
   curve under equal or weaker assumptions; merely sharing the calculus exponent
   is not by itself dominance, but leaves I03 needing an IBE-specific sequential
   mechanism and matching lower.

## 8. Portfolio Accounting

The five candidates are not five independent bets:

- `{I01, I02}` is one unresolved exact-rate fork with two research programs;
- `I06` is downstream of the linear branch at `Delta=0` and has additional
  failure modes;
- `I03` and `I04` are conditional structural explanations whose paper value
  depends on the fork but whose internal validity is audited separately.

Round 1 therefore reports candidate statuses and expected research value without
summing success probabilities across dependent nodes. Finalist count reflects
surviving programs, not an assertion of mutually independent opportunities.

## 9. Amendment Rule

After hash freeze, changes are append-only amendments with reason, time, whether
any probe or new search result had been observed, and a new SHA-256 recorded here
and in `DECISION_LOG.md`. No amendment can alter an already observed idea's gate
to protect it.
