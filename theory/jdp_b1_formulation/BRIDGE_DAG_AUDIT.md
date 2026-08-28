# JDP-B1-FORMULATION-A0 Proof-Dependency DAG Audit

Status: `COMPLETE — OFF-GATE DIAGNOSTIC AFTER BOTH GATE-1 FAILURES`  
Edge vocabulary is exactly the frozen protocol vocabulary.

## 1. Audit convention

A node is kept separate whenever it has a different mathematical quantifier or
could fail independently. `PUBLISHED-WITH-GAP` is counted as a new bridge. An
`UNDEFINED` edge kills the fork even if later conditional edges look plausible.

## 2. FU DAG

```text
[U0 official source prose/definitions]
        |
        | UNDEFINED
        v
[U1 finite normalized model C_norm]
        |
        | NEW-BRIDGE: unbounded-record handling + private utility
        v
[U2 horizon-wide private transcript]
        |                         \
        | PUBLISHED-EXACT          \ PUBLISHED-WITH-GAP
        | Shariff Claim 7           \ target-rate adversarial confidence
        v                           v
[U3 future-only JDP]          [U4 simultaneous confidence widths]
                                      |
                                      | NEW-BRIDGE
                                      v
                              [U5 T-independent width sum]
                                      |
                                      | ELEMENTARY-COMPLETE
                                      v
                              [U6 regret target]

[U2 pure-DP transcript] -- PUBLISHED-WITH-GAP --> [U5 pure-DP target]
[U6 horizon-aware]      -- UNDEFINED ----------> [U7 anytime/doubling]
```

### FU edge table

| Edge | Label | Exact reason |
|---|---|---|
| U0 -> U1 | `UNDEFINED` | The source omits action/parameter scales, reward sensitivity, privacy ranges and a unique adversary quantifier. No algebra maps the literal infinite minimax into `C_norm`. |
| U1 -> U2 | `NEW-BRIDGE` | Shariff's tree mechanism assumes a bounded joint row and produces the old `T`-growing utility. Handling sub-Gaussian realized rewards and obtaining additive utility are not supplied together by a published theorem. |
| U2 -> U3 | `PUBLISHED-EXACT` | Shariff--Sheffet Claim 7: a DP sufficient-statistic sequence implies their future-only JDP action rule by post-processing. |
| U2 -> U4 | `PUBLISHED-WITH-GAP` | Shariff Prop. 4/Thm. 5 and Sarmasarkar confidence results tolerate private perturbations but give a larger perturbation/rate; Chen Thm. 5.3 assumes i.i.d. samples. |
| U4 -> U5 | `NEW-BRIDGE` | No audited theorem bounds cumulative widths by `sqrt(dT)+d/epsilon` for arbitrary exogenous decision sets and private context/reward records. |
| U5 -> U6 | `ELEMENTARY-COMPLETE` | On the confidence event, optimism gives instantaneous regret at most twice the chosen width; finite summation completes the edge. |
| U2 -> pure-DP U5 | `PUBLISHED-WITH-GAP` | The approximate-DP Gaussian/weighted mechanisms do not establish the separate pure-DP target. |
| U6 -> U7 | `UNDEFINED` | No anytime theorem was requested; naive doubling may compose privacy budgets and change the additive term. FU is therefore horizon-aware only. |

### FU bridge count

The first `UNDEFINED` edge kills FU. Even after granting `C_norm`, the target
requires at least two material independent advances: a source-compatible
private mechanism/utility result and an adversarial confidence/width result.
The pure-DP branch is a third gap. FU is not single-bridge.

## 3. FL DAG

```text
[L0 official source prose/definitions]
        |
        | UNDEFINED
        v
[L1 normalized model C_norm]
        |
        | ELEMENTARY-COMPLETE
        v
[L2 finite nonstationary two-action code]
        |
        | NEW-BRIDGE: L_L future-transcript contraction
        v
[L3 cumulative sign-error deficit]
        |
        | ELEMENTARY-COMPLETE
        v
[L4 T-growing regret lower]

[He Prop. 4.3 stochastic estimator route]
        |
        | PUBLISHED-WITH-GAP
        v
[L3 nonstationary deficit]
```

### FL edge table

| Edge | Label | Exact reason |
|---|---|---|
| L0 -> L1 | `UNDEFINED` | The same missing norms, sensitivity, privacy ranges and adversary typing prevent a source-exact finite lower theorem. |
| L1 -> L2 | `ELEMENTARY-COMPLETE` | Given `C_norm`, every displayed code vector has unit norm, `theta_v` is explicitly scaled, the two-action sets and Gaussian rewards are legal, and the sequence is fixed before interaction. |
| L2 -> L3 | `NEW-BRIDGE` | `L_L` is the one proposed future-only JDP transcript-packing/contraction inequality. No mandatory source proves it. |
| L3 -> L4 | `ELEMENTARY-COMPLETE` | For actions `{-u_t,+u_t}`, a wrong sign loses exactly `2|<u_t,theta_v>|`; expectation and summation give `R_T=2D`. |
| He Prop. 4.3 -> L3 | `PUBLISHED-WITH-GAP` | He's estimator is induced under i.i.d. normal context differences. The deterministic two-block code and its future-only transcript are different quantifiers. Using this route would count as another bridge. |

### FL bridge count

After granting `C_norm`, the direct formulation has one proposed new bridge
and an elementary bandit identity. This count is conditional: if `L_L` must be
proved via a separate estimation lower theorem plus a nonstationary embedding,
it becomes double-bridge. At the actual fatal-gate order, L0 -> L1 is
`UNDEFINED`, so FL dies before its conditional count can qualify it.

## 4. Shared dependency audit

| Obligation | FU | FL |
|---|---|---|
| Exact finite source minimax | `UNDEFINED` | `UNDEFINED` |
| Private mechanism | New | Not needed for an all-learners lower bound |
| Adaptive-design concentration | New | Not a positive-algorithm obligation |
| Confidence/optimism lift | Existing only with a rate/interface gap; final algebra complete | Not used |
| Lower information inequality | Not used | New `L_L` |
| Bandit embedding | Finite-action maximization algebra | Exact two-action identity |
| Privacy composition | New at target utility, especially pure DP | Internal to `L_L`; no algorithmic composition |
| Polynomial time | New mechanism must be implementable | No computational restriction |

## 5. Audit verdict

- FU: `UNDEFINED + AT LEAST TWO NEW BRIDGES`.
- FL: `UNDEFINED`; conditionally one explicit bridge, but not source-admitted.
- No fork has an exact source-to-main-theorem path with at most one
  `NEW-BRIDGE` and no `UNDEFINED` edge.

This DAG supports source-typing Terminal C. It does not support Terminal B as
the controlling terminal because FL's conditional graph was deliberately
reduced to one bridge; the earlier source edge is the decisive failure.
