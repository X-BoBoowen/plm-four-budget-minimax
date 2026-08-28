# Proof-Dependency Graph for the Formal Program

Status: `READ-ONLY DEPENDENCY CONSOLIDATION`.

## Main dependency graph

```text
M1 measurable representation
  -> measurable initial fits and O/R approximate minimizers
  -> R3 O branch: initial-fit + calibration + oracle + tail
  -> R3 R branch: two-sample calibration + oracle + tail
  -> public selector + safe fallback
  -> M1 global upper: q + W
  -> algebra W <= 24 X ------------------------------+
                                                        |
source/anchored lower: q + AB + M ------------------+   |
O Walsh family: t(a wedge t) -----------------------+-->+--> main M1 law q + X
P Walsh family: s(b wedge s) -----------------------+   |
legal max-to-sum minimax combination ----------------+   |
algebra X/5 <= W ---------------------------------------+
```

## Node audit

| Node | Type | Status | Critical nonstandard content |
|---|---|---|---|
| M1 interface | foundational/measurability | validated for M1 | Borel first-within-tolerance selections; no arbitrary-class equivalence |
| O upper branch | statistical upper | proved under M1 | outcome-class calibration and normalized variational estimator |
| R upper branch | statistical upper | proved under M1 | two-sample propensity calibration and denominator expansion |
| O lower | information-theoretic | proved | Walsh fuzzy mixture with dictionary capacity `n t^2` |
| P lower | information-theoretic | proved | distinct orientation plus residual-variance safety |
| Lower combination | minimax logic | proved | maximum of lower statements about one outer-supremum minimax value |
| `V`/`W` equivalence | algebra | proved | global six-regime inequalities; no statistical novelty by itself |
| Positive thickening | robustness corollary | proved | same hard family with an unused positive declared budget |

## Publication-critical versus historical routes

The controlling main theorem depends on R3's M1 O/R proofs, not on the
unproved generic TAME theorem statement. R1's A/D selector and R2's
constant-incomplete source route are historical failed paths and have no edge
into the controlling theorem. No O/R proof continuation is open.

## Novelty dependence

Correctness of the main law is already closed. Publication allocation now
depends on two external/non-proof gates only:

1. no primary theorem provides the same complete law by direct or routine
   derivation;
2. the capacity-truncation mechanism and its ML consequences clear the ICLR
   paper floor.

