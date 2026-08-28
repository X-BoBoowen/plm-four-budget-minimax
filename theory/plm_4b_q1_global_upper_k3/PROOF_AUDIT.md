# K3 Proof Audit

## Frozen obligation disposition

| Obligation | Evidence | Status |
|---|---|---|
| Borel global estimator | certified branch maps + public indicators + continuous clip | PASS |
| unique four-cell action | Boolean partition and boundary audit | PASS |
| O certificate used only O-safe | safe-cell table | PASS |
| R certificate used only R-safe | safe-cell table | PASS |
| log fallback | `h^2<=2q` | PASS |
| O-unsafe fallback | `delta/2` analytic subdivision | PASS |
| R-unsafe fallback | mirror subdivision | PASS |
| selected envelope | division-free two-side proof | PASS |
| `V<=W<=4V` | attaining-candidate proof | PASS |
| `X/5<=V<=6X` | four lower comparisons + six exhaustive regimes | PASS |
| Q1 lift | explicit per-`Gamma` Borel competitor | PASS |
| no theorem/estimator drift | assumption ledger | PASS |
| bounded falsifier | analytic attacks + exact fractions scan | PASS |

## Fatal-gate audit

No fatal gate fires. In particular, the false intermediate statement `s>delta` was not used. Its correction does not require a new assumption, modified selector, or rate. All zero and equality cases are handled without division. No solver failure or grid non-hit is used as theorem evidence.

## Dependency chain

```text
certified O/R Borel branch maps
  -> public Borel four-cell estimator
  -> disjoint/exhaustive partition
  -> safe branch certificates OR constant-loss fallback
  -> selected envelope <=2W
  -> W<=4V<=24X
  -> fixed-Gamma expected-L1 bound
  -> infimum comparison
  -> outer Q1 supremum.
```

Every arrow has a named local proof file. The only probabilistic steps are imported certified branch bounds; all new K3 steps are deterministic assembly and minimax ordering.

## Reviewer-2 strongest correctness attack

The strongest attack is that the prompt's non-log shortcut confuses the scale of `h` with the scale of `C_rad h`. Accepting that line would leave a real proof gap. The `delta/2` subdivision closes it uniformly: the upper half is paid by `q`, and the lower half supplies a fixed nuisance budget paid by `X`. Since the split never changes which estimator is run, it is a proof repair rather than theorem drift.

## Scope audit

This audit certifies no lower bound and no matching characterization. The upper proof is complete within its frozen Q1/M1 scope; paper significance and novelty remain unadjudicated.

