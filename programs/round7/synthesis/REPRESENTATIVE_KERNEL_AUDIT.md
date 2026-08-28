# Phase 2R7 Representative-Kernel Design Audit

No kernel was executed. This file audits designs only.

## 1. G01

No G01 branch reached S5.

- `G01-U` had a universal positive certificate but no decisive negative certificate: failure of one inverse-compression representation does not imply a central lower bound.
- `G01-L` had a potentially decisive communication lower certificate but no meaningful positive regime without a second structural theorem.
- `G01-C` was circular before kernel design.

Designing a numerical incidence search after those gates would violate the protocol.

## 2. G02 merged-kernel attempt

The only potentially complete object had to merge `G02-U`, `G02-L`, and `G02-C`, because they share the same version-space restriction tree and the same open adaptive cell.

### Proposed bounded object

For a fixed represented class `F`, form finite depth-`r` trees whose nodes are actual version spaces `V(S)` and whose edges add clean-labeled examples consistent with one fixed target. A node is *extension-robustly ambiguous at scale k* only if every candidate witness of size at most `k` can be spoiled by a future consistent extension while preserving two possible labels at a designated point. This is a purely combinatorial sketch; target error and minimax value are not included in the definition.

### Required decision certificate A — universal positive

A complete positive certificate would have to prove, uniformly for every `VC(F)<=d` and every depth:

1. absence of a deep extension-robust ambiguity tree yields a bounded resilient score or reduction cover;
2. the score/cover parameters are `poly(d)` and do not hide class- or horizon-dependent exponents;
3. the construction is evaluable from declared information-theoretic version-space access;
4. plugging it into Yu–Blanchard/Edelman–Goel preserves the exact adaptive filtration and gives `poly(d,log T)T^{1-c}` expected combined error.

This would be a decisive certificate for `G02-U`.

### Required decision certificate B — uniform or pointwise negative

A complete negative certificate could not be “no decomposition found.” It would have to supply one of:

- **Uniform obstruction:** fixed classes `F_k` independent of `T`, controlled finite VC, legal fixed marginals/targets, and native adversaries with `Omega(T^{1-1/k})` expected combined error for all large `T`, with constants sufficient to refute every universal exponent; or
- **Pointwise obstruction:** one fixed finite-VC class with linear error for arbitrarily large horizons, including a valid finite-VC diagonal compilation.

Every certificate must independently verify class/VC, fixed-class quantifiers, adaptive timing, hidden indicator, iid clean draws, full feedback, and combined-error accounting.

### Exactness/terminability audit

| Requirement | Audit |
|---|---|
| Finite proof obligation | Each proposed tree instance is finite, but no finite completeness theorem bounds the depth needed to certify the universal positive side or produce the negative family. |
| Positive certificate complete | Yes in principle, but it is essentially the all-finite-VC structural theorem. |
| Negative certificate complete | Yes only if the full hard-family/error reduction is included; a failed decomposition or finite counter-tree is insufficient. |
| Failure/timeout interpretation | Explicitly no credit. |
| Exact adaptive filtration | Preserved in the specification. |
| Unknown marginal/hidden indicator | Preserved. |
| Uniform vs pointwise | Preserved and separated. |
| Relation to known dimensions | Would still require two-way comparisons with reduction, resilient, inference, and certificate notions. |
| Post-kernel work | Positive side could use source boosting; negative side could use Yao/coupon templates. |
| Second-breakthrough audit | Fails: a tree-to-score completeness theorem and a quantitative finite-VC bound (or hard-tree-to-error compilation) are distinct unresolved implications. Neither follows routinely from the other. |

### First unavoidable implications

1. **Completeness:** every failure of bounded robust witnessing must yield a nested tree coherent under all future extensions.
2. **Learning relation:** the nested tree must either be quantitatively forbidden by finite VC or convertible into a legal adaptive lower bound.
3. **Rate/access:** the good side must produce `poly(d)` parameters without a hidden enumeration/reduction-dimension oracle.

These are not three formulations of one proved minimax lemma. At current evidence resolution they are separate breakthroughs. A finite counterexample to implication 1 would not decide implication 2; a proof of implication 1 would still leave the finite-VC relation open.

## 3. S5 disposition

`KILL MERGED G02 FORK — NONREPRESENTATIVE/ONE-SIDED KERNEL AND DOUBLE-BREAKTHROUGH STACK`.

The design preserves the native model, but it is not honestly decision-complete: its “positive certificate” is substantially the full universal theorem, while its “negative certificate” is a different full lower-bound construction, and there is no verified finite dichotomy forcing one. Treating these as the two outputs of a bounded test would only rename the research question.

No kernel, enumeration, solver, symbolic search, or experiment was run.

