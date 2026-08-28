# RBF-C0 Paper-Floor and Falsifier Audit

## 1. Paper-floor tests

An almost-surely finite stopping time automatically has some finite
instance-specific `(1-delta)` quantile. Thus the bare word “exists” is not the
scientific contribution; only a uniform, parameter-explicit and structurally
interpretable law could clear the bar.

| Frozen test | Verdict | Evidence |
|---|---|---|
| More than replacing “sufficiently large” by a huge constant | `FAIL` | The residual as stated asks for an explicit quantile. Without a sharp structural law, the deliverable is stopping-time bookkeeping. |
| Nontrivial learning-rate law | `FAIL AS FROZEN` | `B_R3` is false at small `eta`. Primary sources show qualitatively different small/moderate/large-rate behavior, but RBF-C0 has not isolated a valid two-sided law. |
| Explains moderate-rate speed / large-rate variance | `FAIL` | Robertson and “Small Steps No More” report the phenomenon, but an arbitrary conservative upper bound need not explain it. |
| Changes algorithm design or parameter interpretation | `FAIL` | No source-backed design rule, optimal-rate region, or necessity/sufficiency boundary follows merely from existence of some finite quantile. |
| ICLR contribution survives deletion of stopping-time bookkeeping | `FAIL` | After deleting the bookkeeping, no frozen mechanism-level theorem remains. |
| Distinct beyond interface wording | `PASS, BUT INSUFFICIENT` | The closest finite-time works change the algorithm, schedule, regularization, batch, horizon, or probability metric. Field-level distinctness does not itself supply a paper. |

## 2. Paper-floor verdict

Residual A is not a direct literature duplicate in the evidence set, but its
current formulation does not clear the ICLR paper floor. A publishable version
would need a genuine two-sided learning-rate characterization or another
mechanism-level structure; that would be a new formulation, not an automatic
repair authorized by this audit.

This is an independent secondary kill reason. The controlling terminal is the
earlier one-bridge failure because it already proves that the current residual
is not a bounded single-breakthrough allocation.

## 3. Falsifier-feasibility audit

### What a finite history tree could kill

- A depth-bounded tree can refute one **frozen local inequality** if that
  inequality is claimed for every legal history and the tree contains a
  certified violating history.
- It can refute the **exact frozen `B_R3` lemma or theorem schema** at a fixed
  legal parameter choice if the entire claimed horizon is finitely covered.
- It can check a specifically frozen multi-action potential on a finite
  alphabet.

### What it cannot kill

- It cannot refute Residual A's existential statement over all possible
  explicit bounds merely by refuting one potential.
- It cannot refute all proof routes before a necessary local inequality or a
  finite-completeness reduction has been proved.
- Depth `12` is especially nondecisive for the small-eta issue: the necessary
  transient can be made arbitrarily larger than `12` by reducing `eta`.

### Verdict

Cheap direct falsifiability (`G5`-style) is absent for Residual A. The exact
frozen Residual B did not need a tree: the analytic small-eta quantifier
certificate already kills it. No tree was designed or executed.

## 4. Reviewer-2 bottom line

“No direct collision” is not an acceptance reason. The current residual asks
for a quantitative version of several qualitative source steps, has no single
representative falsifier, and lacks a frozen structural statement explaining
the learning-rate bowl. It is distinct but not an investable paper scope.
